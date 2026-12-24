# a=list(range(2,48))
# b={3,23}
# c=1
# d=[]
# q=[]
# for x in range(1,1000):
#     if c <= ((x in a) and (x not in b)):
#         d.append(x)
#
# def ch(x):
#     flag = 0
#     for z in range(2,x):
#         if x%z==0:
#             flag = 1
#             if z not in d:
#                 return 0
#     return flag
#
# for i in range(1,10000):
#     if ch(i):
#         q.append(i)
#
# e=[]
# for s in q:
#     e.append([len([i for i in range(2,s) if s%i==0]),s])
# print(max(e,key=lambda x: (x[0],x[1])))