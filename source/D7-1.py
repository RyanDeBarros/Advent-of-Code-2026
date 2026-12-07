import re

hints: dict = {}
cache: dict[str, tuple[int, int]] = {}


def resolve_hint(name: str) -> tuple[int, int]:
	if name in cache:
		return cache[name]
	else:
		(x, y) = hints[name].pos()
		cache[name] = (x, y)
		return x, y


class DirectHint:
	def __init__(self, x: int, y: int):
		self.x = x
		self.y = y

	def pos(self) -> tuple[int, int]:
		return self.x, self.y


class TranslationHint:
	def __init__(self, from_hint: str, dx: int, dy: int):
		self.from_hint = from_hint
		self.dx = dx
		self.dy = dy

	def pos(self) -> tuple[int, int]:
		x, y = resolve_hint(self.from_hint)
		return x + self.dx, y + self.dy


class BetweenHint:
	def __init__(self, hint1: str, hint2: str):
		self.hint1 = hint1
		self.hint2 = hint2

	def pos(self) -> tuple[int, int]:
		x1, y1 = resolve_hint(self.hint1)
		x2, y2 = resolve_hint(self.hint2)
		return (x1 + x2) // 2, (y1 + y2) // 2


direct_pattern = re.compile(r"(.*) is at (\d+),(\d+)")
translation_pattern = re.compile(r"(.*) is ([+\-]\d+),([+\-]\d+) from (.*)")
between_pattern = re.compile(r"(.*) is between (.*) and (.*)")

for line in open("../inputs/D7.txt", 'r'):
	line = line.strip()

	m = re.match(direct_pattern, line)
	if m:
		hints[m.group(1)] = DirectHint(int(m.group(2)), int(m.group(3)))

	m = re.match(translation_pattern, line)
	if m:
		hints[m.group(1)] = TranslationHint(m.group(4), int(m.group(2)), int(m.group(3)))

	m = re.match(between_pattern, line)
	if m:
		hints[m.group(1)] = BetweenHint(m.group(2), m.group(3))

x, y = resolve_hint("SHOVEL")
print(f"{x},{y}")
