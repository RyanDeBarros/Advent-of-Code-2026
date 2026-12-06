grid = [[c for c in line.strip()] for line in open("../inputs/D3.txt", 'r')]

print(sum(
	sum(
		sum(
			1 if grid[y + j][x + i] == '#' and grid[y + i][x - j] == '#' and grid[y + i + j][x + i - j] == '#'
			else 0
			for i in range(1, len(grid[y]) - x)
			for j in range(min(len(grid) - y - i, x + 1))
		)
		if grid[y][x] == '#'
		else 0
		for x in range(len(grid[y]))
	)
	for y in range(len(grid))
))
