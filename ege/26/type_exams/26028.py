with open('../../../files/2603.txt') as f:
    N, S = map(int, f.readline().split())
    candidates = []
    for i in f:
        ID, r1, r2, r3, rs = map(int, i.split())
        candidates.append([r1 + r2 + r3, rs, ID])

candidates = sorted(candidates, key=lambda x: (-x[0], -x[1], x[2]))

half = candidates[:S][-1][0]
ID_pass = 0
for candidate in candidates[:S][::-1]:
    if candidate[0] != half:
        ID_pass = candidate[2]
        break

cnt = sum(i[0] == half for i in candidates[::-1])

print(ID_pass, cnt)
