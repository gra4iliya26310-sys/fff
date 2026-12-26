f = open('input.txt')
fin  = open('output.txt','w')
qwer = {}
for i in f:
    for j in i.split():
        print(qwer.get(j,0),file=fin)
        qwer[j] = qwer.get(j,0)+1
    
fin.close()
f.close()