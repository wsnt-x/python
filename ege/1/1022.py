from itertools import *

graph = 'DE EF FG GA AC CB BD CD CE CF CG'.split()
matrix = '234567 17 157 156 134 14 123'.split()

print(*range(1, 8))
for line in permutations('ABCDEFG'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)
