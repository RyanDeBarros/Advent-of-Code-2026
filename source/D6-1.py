mapping: dict[int, set[int]] = {}

for line in open("../inputs/D6.txt", 'r'):
	dash = line.find('-')
	lhs = int(line[:dash])
	if lhs not in mapping:
		mapping[lhs] = set()
	for rhs in line[dash+1:].split(','):
		rhs = int(rhs)
		if rhs not in mapping:
			mapping[rhs] = set()

		mapping[lhs].add(rhs)
		mapping[rhs].add(lhs)


while len(mapping) > 1:
	outer_ring = set()
	for light, adjacent in mapping.items():
		if len(adjacent) < 4:
			outer_ring.add(light)

	for light in outer_ring:
		adjacent = mapping[light]
		for adj in adjacent:
			mapping[adj].remove(light)
		mapping.pop(light)


print(list(mapping)[0])
