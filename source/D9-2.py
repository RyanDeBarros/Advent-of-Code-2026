from enum import Enum


class ConnectState(Enum):
	BLOCKED = 0
	FREE = 1
	CONNECTING = 2


class PartialState(Enum):
	NONE = 0
	RIGHT = 1
	DOWN = 2
	LEFT = 3
	UP = 4


grid = [[c for c in line.strip()] for line in open("../inputs/D9.txt")]
partials = [[PartialState.NONE for _ in range(len(grid[j]))] for j in range(len(grid))]
forbidden: list[list[set[tuple[int, int]]]] = [[set() for _ in range(len(grid[j]))] for j in range(len(grid))]

unknown = []
new_unknown = [(i, j) for j in range(len(grid)) for i in range(len(grid[j])) if grid[j][i] == '.']

dx = (1, 0, -1, 0)
dy = (0, 1, 0, -1)
prt = (PartialState.RIGHT, PartialState.DOWN, PartialState.LEFT, PartialState.UP)

CHECK_LOOPING: bool


def loops(x1, y1, x2, y2) -> bool:
	ogx, ogy = x2, y2
	if (ogx, ogy) in forbidden[y1][x1]:
		return True

	incoming = partials[y2][x2]
	match incoming:
		case PartialState.RIGHT:
			x2 += 1
		case PartialState.DOWN:
			y2 += 1
		case PartialState.LEFT:
			x2 -= 1
		case PartialState.UP:
			y2 -= 1

	while partials[y2][x2] == PartialState.NONE:
		k = -1
		match grid[y2][x2]:
			case '|':
				if incoming == PartialState.DOWN:
					k = 1
				elif incoming == PartialState.UP:
					k = 3

			case '-':
				if incoming == PartialState.RIGHT:
					k = 0
				elif incoming == PartialState.LEFT:
					k = 2

			case 'F':
				if incoming == PartialState.LEFT:
					k = 1
				elif incoming == PartialState.UP:
					k = 0

			case '7':
				if incoming == PartialState.RIGHT:
					k = 1
				elif incoming == PartialState.UP:
					k = 2

			case 'L':
				if incoming == PartialState.LEFT:
					k = 3
				elif incoming == PartialState.DOWN:
					k = 0

			case 'J':
				if incoming == PartialState.RIGHT:
					k = 3
				elif incoming == PartialState.DOWN:
					k = 2

			case '.':
				break

		assert k >= 0 or grid[y2][x2] == '.'
		incoming = prt[k]
		px, py = x2, y2
		x2 += dx[k]
		y2 += dy[k]
		if (x2, y2) in forbidden[py][px] or (px, py) in forbidden[y2][x2]:
			x2 = x1
			y2 = y1
			break

	if x2 == x1 and y2 == y1:
		forbidden[y1][x1].add((ogx, ogy))
		forbidden[ogy][ogx].add((x1, y1))
		return True
	else:
		return False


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


def can_connect(i: int, j: int, k: int, adj_state: ConnectState) -> bool:
	if adj_state == ConnectState.BLOCKED:
		return False

	if adj_state == ConnectState.CONNECTING:
		return True

	if not CHECK_LOOPING:
		return adj_state == ConnectState.FREE

	ti = i + dx[k]
	tj = j + dy[k]

	if partials[tj][ti] == PartialState.NONE:
		return True

	return not loops(i, j, ti, tj)


def update(i: int, j: int, connected: tuple[ConnectState, ...]):
	connectable = [can_connect(i, j, k, connected[k]) for k in range(len(connected))]
	unblocked_count = sum(1 if c else 0 for c in connectable)
	unblocked = [False] * 4
	for m in range(4):
		if connected[m] == ConnectState.CONNECTING:
			partials[j][i] = prt[m]

			unblocked[m] = True
			for n in range(m + 1, 4):
				if connected[n] == ConnectState.CONNECTING:
					unblocked[n] = True
					grid[j][i] = direct_connection_char(unblocked)
					partials[j][i] = PartialState.NONE
					return

			if unblocked_count == 2:
				for n in range(4):
					if m != n and connectable[n]:
						unblocked[n] = True
						grid[j][i] = direct_connection_char(unblocked)
						partials[j][i] = PartialState.NONE
						return
			else:
				new_unknown.append((i, j))
				return

	partials[j][i] = PartialState.NONE
	if unblocked_count == 2:
		for n in range(4):
			if connected[n] == ConnectState.FREE:
				unblocked[n] = True

		grid[j][i] = direct_connection_char(unblocked)
		return
	elif unblocked_count > 2:
		new_unknown.append((i, j))


def resolve(i: int, j: int):
	if grid[j][i] != '.':
		return

	connected = tuple(connect_state(i, j, k) for k in range(4))
	update(i, j, connected)


CHECK_LOOPING = False
while len(new_unknown) != len(unknown):
	unknown = new_unknown
	new_unknown = []

	for i, j in unknown:
		resolve(i, j)


unknown = []
CHECK_LOOPING = True
while len(new_unknown) != len(unknown):
	unknown = new_unknown
	new_unknown = []

	for i, j in unknown:
		resolve(i, j)


if len(new_unknown) == 2:
	CHECK_LOOPING = False

	x1, y1 = new_unknown[0]
	x2, y2 = new_unknown[1]
	resolve(x1, y1)
	resolve(x2, y2)

	assert grid[y1][x1] != '.'
	assert grid[y2][x2] != '.'
else:
	assert len(new_unknown) == 0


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
