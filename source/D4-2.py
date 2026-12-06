def matches(instruction: str, barcode: str) -> bool:
	i = 0
	while i < len(barcode):
		subcode = barcode[i:min(i + len(instruction), len(barcode))]
		i += len(subcode)
		subinstruction = instruction[:len(subcode)]

		for j in range(len(subinstruction)):
			if subcode[j] == '?':
				continue
			elif subinstruction[j] == '?':
				instruction = instruction[:j] + subcode[j] + instruction[j + 1:]
			elif subinstruction[j] != subcode[j]:
				return False

	return True


def shortest_sequence(barcode: str) -> int:
	for end in range(1, len(barcode)):
		if matches(barcode[:end], barcode):
			return end
	return len(barcode)


print(shortest_sequence(''.join(barcode.strip() for barcode in open("../inputs/D4.txt", 'r'))))
