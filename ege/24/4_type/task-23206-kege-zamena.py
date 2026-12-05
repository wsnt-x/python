from string import printable as alph

with open("files/24_23206.txt") as f:
    data = f.readline()

for i in alph[:10:2]:
    data = data.replace(i, " *")

data = data.split()

ans = 0
for line in data:
    if line[0] != '*': continue

    cnt_s = line.count("S")
    len_line = len(line)

    while cnt_s > 35:
        if line[-1] == "S": cnt_s -= 1
        len_line -= 1
        line = line[:-1]
    if cnt_s == 35:
        ans = max(ans, len_line)

print(ans)
