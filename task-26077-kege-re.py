from re import *

with open('files/24_26077.txt') as f:
    data = f.readline()

# 0-9 A-Z
# data = '****G***1***3**G***'

pattern = 'G([^G13579]*[13579]){45}[^G13579]*'

matches = [match.group() for match in finditer(pattern,data)]

print(len(max(matches,key=len)))
