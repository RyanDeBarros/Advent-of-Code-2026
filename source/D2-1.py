mapping = ['r', 'o', 'y', 'g', 'b', 'v']

distance = 0

for c in open("../inputs/D2.txt", 'r').readline():
	distance += (mapping.index(c) - distance % len(mapping) - 1) % len(mapping) + 1

print(distance)
