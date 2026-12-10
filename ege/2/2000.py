print('x y z w')
for x in 0,1:
    for y in range(2):
        for z in [0,1]:
            for w in (0,1):
                F = (x or y) and (not (y==z)) and (not w)
                if F:
                    print(x,y,z,w)
                # когда и истинно и ложно
                print(x,y,z,w)
