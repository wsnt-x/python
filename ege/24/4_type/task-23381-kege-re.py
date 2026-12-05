from re import finditer
from string import ascii_uppercase as alph

with open("files/24_23381.txt") as f:
    data = f.readline()

# pattern = r'[02468]([A-Z])\1*[02468]'
ans = 0
for i in alph:
    pattern = rf"[02468]{i}*[02468]"
    matches = [match.group() for match in finditer(pattern, data)]
    ans = max(ans, len(max(matches, key=len)))

print(ans)
