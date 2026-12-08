def berechnen(zahl1, operation, zahl2):
    
    if operation == "+":
        return(zahl1 + zahl2)
    elif  operation == "-":
        return(zahl1 - zahl2)
    elif operation == "*":
        return(zahl1 * zahl2)
    elif operation == "/":
        return(zahl1 / zahl2)
    else:
        return False


def rechnung_abfragen():
    richtig= False
    while not richtig:
        eingabe= input("Gib eine Rechnung ein. Die erlaubte operationen sind +, -, *, /")
        try:
            zahl1, operation, zahl2= eingabe.split(" ")
            
            zahl1= float(zahl1)
            zahl2= float(zahl2)
            richtig= True

        except:
          print("Bitte gib eine gültige Rechnung ein.") 
          richtig= False
        
    return berechnen(zahl1, operation, zahl2)

      

resultat = rechnung_abfragen()
print('Resultat:', resultat)