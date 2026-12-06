grid = [[c for c in line.strip()] for line in open("../inputs/D3.txt", 'r')]

print(sum(
	sum(
		sum(
			1 if grid[y][x + i] == '#' and grid[y + i][x] == '#' and grid[y + i][x + i] == '#'
			else 0
			for i in range(1, min(len(grid[y]) - x, len(grid) - y))
		)
		if grid[y][x] == '#'
		else 0
		for x in range(len(grid[y]))
	)
	for y in range(len(grid))
))
