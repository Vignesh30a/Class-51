oF = open('uf.txt','w')
F = open('r.txt','w')
iF = open('r.txt','r')
lssf = set()
print("Eliminatating duplicate line.....")
for l in iF:
    if l not in lssf:
        oF.write(l)
        lssf.add(l)
iF.close()
oF.close()
F.close()