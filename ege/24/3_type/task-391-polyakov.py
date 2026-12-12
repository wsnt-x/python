with open(r"files/24-391.txt") as f:
    data = f.readline()

data = data.split("ABC")

# ****ABC********ABC*******ABC****ABC**
# ****   ********   *******   ****   **

ans = 10**10
for i in range(1, len(data) - 108 - 1):
    line = 'ABC' + 'ABC'.join(data[i:i + 109]) + 'ABC'
    next_line = data[i + 109]
    j, len_next_line = 0, len(next_line)
    while j < len_next_line and next_line[j] == 'C':
        j+=1
    len_line = len(line) + (j if j else 0) + (1 if j == len_next_line else 0)
    ans = min(ans,len(line))
print(ans)
