from collections import Counter

mapping = ['r', 'o', 'y', 'g', 'b', 'v']

pgm = Counter(c for c in open("../inputs/D2.txt", 'r').readline())

distance = 0
last = 0

optimal = [mapping[0]] + mapping[:0:-1]
for i, c in enumerate(optimal):
	count = pgm[c]
	if count != 0:
		distance += count * len(mapping) - (last - mapping.index(c)) % len(mapping)
		last = mapping.index(c)

print(distance)
