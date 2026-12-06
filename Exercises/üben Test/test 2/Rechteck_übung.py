def oben_unten(breite):
    print(f'::{"=" * breite}::')

def rand(abstand):
    print(f'||{" " * abstand}||')

def rechteck(breite, höhe):
    oben_unten(breite)
    for i in range(höhe):
        rand(breite)
    oben_unten(breite)

print('--- 0x0 ---')
rechteck(0, 0)
print('--- 1x1 ---')
rechteck(1, 1)
print('--- 5x3 ---')
rechteck(5, 3)
        