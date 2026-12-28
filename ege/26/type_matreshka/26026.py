with open('files/2607.txt') as f:
    n = int(f.readline())
    diameters = sorted([int(i) for i in f], reverse=True)

cnt = 1
last = diameters[0]
for i in diameters[1:]:
    if last-i>=4:
        cnt+=1
        last=i
print(cnt,last)