from collections import Counter
from math import prod

print(prod(
	id for id, _ in Counter(
		int(line.strip()) for line in open("../inputs/D1.txt", 'r')
	).most_common()[:-4:-1]
))
