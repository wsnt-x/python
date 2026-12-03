from itertools import *
k=0
for i in set(permutations('ХОЧУ СОТКУ')):
    s=''.join(i)
    if s[0] not in 'У ' and s[-1]!=' ' and s.split()[1][0]!='У' and 'ХОЧУ СОТКУ' not in s:
        k+=1
print(k)