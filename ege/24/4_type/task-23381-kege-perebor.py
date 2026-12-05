from string import printable as alph

with open("files/24_23381.txt") as f:
    data = f.readline()

data = "8*******8******6*****4"

ans = cnt = 0
flag = True

for i in range(len(data) - 1):
    if data[i] in alph[:10:2]:
        cnt = 2
        flag = True
    elif data[i + 1] in alph[:10:2]:
        cnt += 1
        if flag:
            ans = max(ans, cnt)
    elif data[i] == data[i + 1]:
        cnt += 1
    else:
        flag = False
