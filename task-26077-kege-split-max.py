with open('files/24_26077.txt') as f:
    data = f.readline()

data = data.translate(str.maketrans("13579", "*****"))
data = data.replace("G", " G")

ans = 0
for i in data.split():
    if i[0]!='G':
        continue
    cnt = i.count("*")
    while cnt > 45:
        if i[-1] == "*":
            cnt -= 1
        i = i[:-1]
    if cnt == 45:
        ans = max(ans, len(i))
print(ans)
