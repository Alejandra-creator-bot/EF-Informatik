
'''
def einzahlen(konto):
    betrag = int(input("Betrag: "))
    konto += betrag
    return konto

def auszahlen(konto):
    betrag = int(input("Betrag: "))
    konto -= betrag
    return konto

def bank():
    konto = 100

    konto= einzahlen(konto)
    konto= auszahlen(konto)

    print("Kontostand:", konto)

bank()
'''
'''
def spieler_eingeben(name):
    name = input("Name: ")
    return name

def punkt_hinzufuegen(punkte):
    punkte += 10
    return punkte

def punkt_abziehen(punkte):
    punkte -= 5
    return punkte

def spiel():
    punkte= 0
    name= ""

    name= spieler_eingeben(name)

    for i in range(3):

        aktion = input("gewonnen oder verloren? ")

        if aktion == "gewonnen":
            punkte= punkt_hinzufuegen(punkte)

        elif aktion == "verloren":
            punkte= punkt_abziehen(punkte)

    print(name)
    print("Punkte:", punkte)

spiel()
'''
from random import randint
 
def to_int(geraten):
    try:
        geraten = int(geraten)
    except:
        geraten = -1
    return geraten
 
def is_valid(geraten):
    if geraten < 0 or geraten > 100:
        geraten = -1
    return geraten

 
def abfrage(runde):
    geraten = -1
    while geraten < 0:
        geraten = input(f'{runde}. Versuch: Gib eine ganze Zahl zwischen 0 und 100 ein: ')
        geraten= to_int(geraten)
        geraten= is_valid(geraten)
    return geraten

 
def play():
    gesucht = randint(0, 100)
    runde= 1
    geraten= -1
    while geraten != gesucht:
        geraten= abfrage(runde)
        runde = runde + 1
        if geraten > gesucht:
            print('Die eingegebene Zahl ist zu gross')
        elif geraten < gesucht:
            print('Die eingegebene Zahl ist zu klein')
    print(f'Bravo, du hast in {runde} Runden die gesuchte Zahl {gesucht} gefunden.')
 
play()