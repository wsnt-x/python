from string import ascii_uppercase, printable

with open("files/24_23381.txt") as f:
    data = f.readline()

for i in printable[:10:2]:
    data = data.replace(i, "* *")

data = data.split()

ans = 0
for line in data:
    if (
        line[0] + line[-1] == "**"
        and len(set(line[1:-1])) == 1
        and line[1] in ascii_uppercase
    ):
        ans = max(ans, len(line))
print(ans)
