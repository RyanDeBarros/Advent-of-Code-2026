from itertools import product


class AppendCommand:
	def __init__(self, num: int):
		self.num = num

	def exec(self, display: int) -> int:
		return int(f"{display}{self.num}")


class MultiplyCommand:
	def __init__(self, num: int):
		self.num = num

	def exec(self, display: int) -> int:
		return display * self.num


class DivideCommand:
	def __init__(self, num: int):
		self.num = num

	def exec(self, display: int) -> int:
		return display // self.num


class ReplaceCommand:
	def __init__(self, src, dst):
		self.src = src
		self.dst = dst

	def exec(self, display: int) -> int:
		return int(str(display).replace(str(self.src), str(self.dst)))


class OctCommand:
	def exec(self, display: int) -> int:
		return int(f"{display:o}")


class BkspCommand:
	def exec(self, display: int) -> int:
		x = str(display)[:-1]
		return int(x) if len(x) > 0 else 0


def parse_commands(string: str) -> list:
	commands = []
	for substr in string.split():
		substr = substr[1:-1]
		if len(substr) == 1:
			commands.append(AppendCommand(int(substr[0])))
		if substr[0] == '*':
			commands.append(MultiplyCommand(int(substr[1])))
		if substr[0] == '/':
			commands.append(DivideCommand(int(substr[1])))
		if substr[1:3] == '->':
			commands.append(ReplaceCommand(int(substr[0]), int(substr[3])))
		if substr == 'oct':
			commands.append(OctCommand())
		if substr == 'bksp':
			commands.append(BkspCommand())
	return commands


commands = parse_commands(open("../inputs/D5.txt", 'r').readline())
outputs = set()
for i in range(4):
	for combo in product(commands, repeat=i):
		display = 0
		for command in combo:
			display = command.exec(display)
		outputs.add(display)

print(sum(outputs))
