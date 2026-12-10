from enum import Enum

grid = [[c for c in line.strip()] for line in open("../inputs/D9.txt")]

unknown = []
new_unknown = [(i, j) for j in range(len(grid)) for i in range(len(grid[j])) if grid[j][i] == '.']

dx = (1, 0, -1, 0)
dy = (0, 1, 0, -1)


class ConnectState(Enum):
	BLOCKED = 0
	FREE = 1
	CONNECTING = 2


def connect_state(i: int, j: int, k: int) -> ConnectState:
	ti = i + dx[k]
	tj = j + dy[k]
	if tj < 0 or tj >= len(grid) or ti < 0 or ti >= len(grid[tj]):
		return ConnectState.BLOCKED

	c = grid[tj][ti]
	if c == '.':
		return ConnectState.FREE
	elif c == '#':
		return ConnectState.BLOCKED

	if dx[k] == 1:
		connect_set = ('-', '7', 'J')
	elif dx[k] == -1:
		connect_set = ('-', 'F', 'L')
	elif dy[k] == 1:
		connect_set = ('|', 'L', 'J')
	elif dy[k] == -1:
		connect_set = ('|', 'F', '7')
	else:
		assert False

	return ConnectState.CONNECTING if c in connect_set else ConnectState.BLOCKED


def direct_connection_char(unblocked: list[bool]) -> str:
	right, down, left, up = unblocked[:4]
	if right:
		if down:
			return 'F'
		elif left:
			return '-'
		elif up:
			return 'L'
		else:
			return '.'
	elif down:
		if left:
			return '7'
		elif up:
			return '|'
		else:
			return '.'
	elif left:
		if up:
			return 'J'
		else:
			return '.'
	else:
		return '.'


def connection_char(connected: tuple[ConnectState, ...]) -> tuple[str, bool]:
	unblocked_count = sum(1 if state != ConnectState.BLOCKED else 0 for state in connected)
	unblocked = [False] * 4
	for j in range(4):
		if connected[j] == ConnectState.CONNECTING:
			unblocked[j] = True
			for i in range(j + 1, 4):
				if connected[i] == ConnectState.CONNECTING:
					unblocked[i] = True
					return direct_connection_char(unblocked), True

			if unblocked_count == 2:
				for i in range(4):
					if connected[i] == ConnectState.FREE:
						unblocked[i] = True
						return direct_connection_char(unblocked), True

				assert False
			else:
				return '.', False

	if unblocked_count == 2:
		for i in range(4):
			if connected[i] == ConnectState.FREE:
				unblocked[i] = True

		return direct_connection_char(unblocked), True
	elif unblocked_count > 2:
		return '.', False
	else:
		return '.', True


def resolve(i: int, j: int) -> bool:
	global grid

	if grid[j][i] != '.':
		return True

	connected = tuple(connect_state(i, j, k) for k in range(4))
	grid[j][i], resolved = connection_char(connected)
	return resolved


while len(new_unknown) != len(unknown):
	unknown = new_unknown
	new_unknown = []

	for i, j in unknown:
		if not resolve(i, j):
			new_unknown.append((i, j))


duration = 0
for j in range(len(grid)):
	for i in range(len(grid[j])):
		cost = 0
		if grid[j][i] == '|':
			cost = 2
		elif grid[j][i] == '-':
			cost = 3
		elif grid[j][i] == 'F':
			cost = 5
		elif grid[j][i] == '7':
			cost = 7
		elif grid[j][i] == 'L':
			cost = 11
		elif grid[j][i] == 'J':
			cost = 13

		duration += cost * (1 + j + 1000 * i)


print(duration)
