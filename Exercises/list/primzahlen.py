liste=[]

for i in range(0, 101):
    zähler= 0
    for j in range(1, 101):
        if i % j == 0:
            zähler += 1
    
    if zähler == 2:
        liste.append(i)
print(liste)