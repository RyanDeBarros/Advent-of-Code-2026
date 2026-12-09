lines = [line.strip() for line in open("../inputs/D8.txt")]

seed = lines[0][6:]
start = int(lines[1][16:])
length = int(lines[2][17:])

step = 0
while len(seed) < start + length:
	dupl = seed[step:2*step+1]
	step += 1
	seed += dupl[::-1]

print(seed[start-1:start-1+length])
