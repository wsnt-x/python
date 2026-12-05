from re import finditer

with open("files/24_23206.txt") as f:
    data=f.readline()

# data = '4(**S)(S)(***S)(***S)(***S)...'

pattern = r'[02468]([^02468S]*S){35}[^02468S]*'

matches = [match.group() for match in finditer(pattern,data)]

print(len(max(matches,key=len)))
