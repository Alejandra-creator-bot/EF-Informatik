'''
def oben_unten(n):
    print("*" * n )
    


def rand(m):  
    print(f"*{" " * m}*")


def rechteck(Sterne, schleife):
    if Sterne < 0 or schleife < 0:
                raise ValueError("Die Eingaben können nicht kleiner als 0 sein.")
    oben_unten(Sterne)
    for i in range(schleife):
        rand(Sterne-2)
    oben_unten(Sterne)

rechteck(-6,-6)
'''
def f1(list_in):
    list_in.append(9)
    return id(list_in)

nums = [1, 2, 3]

if nums == f1(nums):
    print('Jabba')
else:
    print('Bazinga')
print(nums)