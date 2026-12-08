import re

hints: dict[str, list] = {}
cache: dict[str, tuple[int, int]] = {}


def resolve_hint(name: str, seen: set[str], depth: int) -> tuple[int, int, bool]:
	if name in cache:
		x, y = cache[name]
		return x, y, True

	if name in seen or depth <= 0:
		return 0, 0, False

	seen.add(name)

	try:
		for hint in hints[name]:
			x, y, found = hint.pos(seen, depth - 1)

			if found:
				cache[name] = x, y
				return x, y, True

		return 0, 0, False

	finally:
		seen.remove(name)


class DirectHint:
	def __init__(self, x: int, y: int):
		self.x = x
		self.y = y

	def pos(self, seen: set, depth: int) -> tuple[int, int, bool]:
		return self.x, self.y, True


class TranslationHint:
	def __init__(self, from_hint: str, dx: int, dy: int):
		self.from_hint = from_hint
		self.dx = dx
		self.dy = dy

	def pos(self, seen: set, depth: int) -> tuple[int, int, bool]:
		x, y, found = resolve_hint(self.from_hint, seen, depth)
		return x + self.dx, y + self.dy, found


class BetweenHint:
	def __init__(self, hint1: str, hint2: str):
		self.hint1 = hint1
		self.hint2 = hint2

	def pos(self, seen: set, depth: int) -> tuple[int, int, bool]:
		x1, y1, f1 = resolve_hint(self.hint1, seen, depth)
		x2, y2, f2 = resolve_hint(self.hint2, seen, depth)
		return (x1 + x2) // 2, (y1 + y2) // 2, f1 and f2


class AcrossHint:
	def __init__(self, center_hint: str, end_hint: str):
		self.center_hint = center_hint
		self.end_hint = end_hint

	def pos(self, seen: set, depth: int) -> tuple[int, int, bool]:
		x1, y1, f1 = resolve_hint(self.center_hint, seen, depth)
		x2, y2, f2 = resolve_hint(self.end_hint, seen, depth)
		return 2 * x1 - x2, 2 * y1 - y2, f1 and f2


def add_hint(name: str, hint):
	if name not in hints:
		hints[name] = []

	hints[name].append(hint)


direct_pattern = re.compile(r"(.*) is at (\d+),(\d+)")
translation_pattern = re.compile(r"(.*) is ([+\-]\d+),([+\-]\d+) from (.*)")
between_pattern = re.compile(r"(.*) is between (.*) and (.*)")

for line in open("../inputs/D7.txt", 'r'):
	line = line.strip()

	m = re.match(direct_pattern, line)
	if m:
		add_hint(m.group(1), DirectHint(int(m.group(2)), int(m.group(3))))

	m = re.match(translation_pattern, line)
	if m:
		add_hint(m.group(1), TranslationHint(m.group(4), int(m.group(2)), int(m.group(3))))
		add_hint(m.group(4), TranslationHint(m.group(1), -int(m.group(2)), -int(m.group(3))))

	m = re.match(between_pattern, line)
	if m:
		add_hint(m.group(1), BetweenHint(m.group(2), m.group(3)))
		add_hint(m.group(2), AcrossHint(m.group(1), m.group(3)))
		add_hint(m.group(3), AcrossHint(m.group(1), m.group(2)))

target = "X"
hints_left = set(hints.keys())
old_len = 0
while target in hints_left:
	assert old_len != len(hints_left)
	old_len = len(hints_left)
	print(len(hints_left))

	new_hints_left = set()
	for name in hints_left:
		cached = False
		for h in hints[name]:
			x, y, exists = h.pos(set(), 5)
			if exists:
				cached = True
				cache[name] = x, y

		if not cached:
			new_hints_left.add(name)

	hints_left = new_hints_left

x, y = cache[target]
print(f"{x},{y}")
