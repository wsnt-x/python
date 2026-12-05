from string import printable as alph

with open("files/24_23206.txt") as f:
    data = f.readline()

ans = cnt_S = cnt = 0
for i in data:
    if i in alph[:10:2]:
        cnt_S = cnt = 0
    elif i == "S":
        cnt_S += 1
    cnt += 1
    if cnt_S == 35:
        ans = max(ans, cnt)

print(ans)
