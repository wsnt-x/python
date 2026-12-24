from itertools import *

def f(x):
    p=10<=x<=25
    q=15<=x<=30
    r=25<=x<=40
    a=a1<=x<=a2
    return (q<=(not r)) and a and not p

line_a=sorted([10,25,15,30,25,40])
line_x=[10.1,25.1,15.1,30.1,25.1]
ans=[]
for a1,a2 in combinations(line_a,2):
    if all(not f(x) for x in line_x):
        ans.append(a2-a1)
print(max(ans))