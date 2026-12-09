from math import sqrt, floor

lines = [line.strip() for line in open("../inputs/D8.txt")]

seed = lines[0][6:]
start = int(lines[1][16:]) + 100000000000000
length = int(lines[2][17:])


def reduce(x: int) -> int:
	while x >= len(seed):
		step = floor((sqrt(1 + 8 * (x - len(seed))) - 1) / 2) + 1
		first = len(seed) + (step * (step - 1)) // 2
		x = 2 * (step - 1) + first - x
	return x


print(''.join([seed[reduce(x - 1)] for x in range(start, start + length)]))
