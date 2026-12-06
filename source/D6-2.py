from itertools import product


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


class Coordinate:
	def __init__(self, x: int, y: int, tip_dir: int):
		self.x = x
		self.y = y
		self.tip_dir = tip_dir

	def next_tip(self) -> "Coordinate":
		if self.tip_dir == 0:
			offset = (1, 0)
		elif self.tip_dir == 1:
			offset = (0, 1)
		elif self.tip_dir == 2:
			offset = (-1, 0)
		elif self.tip_dir == 3:
			offset = (0, -1)
		else:
			assert False
		return Coordinate(self.x + offset[0], self.y + offset[1], self.tip_dir)

	def point(self) -> tuple[int, int]:
		return self.x, self.y


def subgrow(a: int, b: int) -> int:
	assert a != b
	return max(a, b) if max(a, b) > 0 else min(a, b)


def grow(a: Coordinate, b: Coordinate) -> Coordinate:
	return Coordinate(subgrow(a.x, b.x), subgrow(a.y, b.y), -1)


start = 1
starting_adj: list[int] = []

adj_left = list(mapping[start])
starting_adj.append(adj_left.pop(0))

while len(adj_left) > 0:
	light = adj_left.pop(0)
	if len(mapping[light].intersection(mapping[starting_adj[-1]]).difference({ start })) > 0:
		starting_adj.append(light)
	else:
		adj_left.append(light)

coordinates: dict[int, Coordinate] = {start: Coordinate(0, 0, -1)}
seen = {start}
current_ring: dict[int, Coordinate] = {}
for i, light in enumerate(starting_adj):
	current_ring[light] = Coordinate(0, 0, i).next_tip()
	seen.add(light)

while len(current_ring) > 0:
	coordinates.update(current_ring)
	adj_ring: dict[int, list[int]] = {}

	for light, coord in current_ring.items():
		for adj in mapping[light].difference(seen):
			if adj not in adj_ring:
				adj_ring[adj] = []
			adj_ring[adj].append(light)

	current_ring = {}
	for light, prev in adj_ring.items():
		seen.add(light)
		if len(prev) == 1:
			current_ring[light] = coordinates[prev[0]].next_tip()
		elif len(prev) == 2:
			current_ring[light] = grow(coordinates[prev[0]], coordinates[prev[1]])
		else:
			assert False


def apply_mat(mat: tuple[tuple[int, int], tuple[int, int]], point: tuple[int, int]) -> tuple[int, int]:
	return mat[0][0] * point[0] + mat[1][0] * point[1], mat[0][1] * point[0] + mat[1][1] * point[1]


def add_points(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
	return a[0] + b[0], a[1] + b[1]


cartesian_sequence = [(1, 0), (0, 1), (-1, 0), (0, -1)]

for i in product(range(4), repeat=4):
	mat_origin = (cartesian_sequence[i[0]], cartesian_sequence[i[1]])
	mat_vector = (cartesian_sequence[i[2]], cartesian_sequence[i[3]])

	p1 = apply_mat(mat_origin, (47, 30))
	p2 = add_points(p1, apply_mat(mat_vector, coordinates[2].point()))
	p3 = add_points(p1, apply_mat(mat_vector, coordinates[3].point()))

	if p2 == (29, 59) and p3 == (56, 35):
		print(add_points(p1, apply_mat(mat_vector, coordinates[2026].point())))
