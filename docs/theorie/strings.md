# Mehrzeiliger Text

brief= '''Hallo, wie geht's Marco?
Ich freue mich dich kennenzulernen.
'''
print(brief)

name= "Marco"
brief= f'''Hallo, wie gehts {name}?
Ich freue mich dich kenenzulernen.
'''
print(brief)

# --> Beides geht mit """ """, f""" """

# Zugriff
str[start:ende:schrittweite]

vorname = 'Reto'
print(vorname[0:2]) 
--> Re
# Von Stelle 0 bis ohne mit Stelle 2

print(vorname[1:]) 
--> eto
# Alle ausser der 1. printen

print(namen[0::2])
--> t
# von Stelle 0 bis ende jeden 2. Buchstabe

print(vorname[::-1])
# rückwärt, schritt -1

# in
name = 'Maria'
for buchstabe in name:
    print(buchstabe, end= " ")
--> M a r i a

if "a" in name:
    print("enthält a")
--> kontrolliert ob "a" enthalten

