'''
def uhrzeit_umwandeln(text):
    zeit=[]
    try:
        text= text.split(":")
    except:
        return False

    if len(text) != 2:
        return False
    
    try:
        stunden= int(text[0])
        minuten= int(text[1])
    except:
        return False
   
    if 0 <= stunden <= 23 and 0 <= minuten <= 59:
        return[stunden, minuten]
    else:
        return False
   
      


tests = ['07:45', '23:59', '00:00', '24:00', '12:60', 'zwölf', '12-30', '', '12:3a', '7:45', '12:30:00', ' 7:45']
for t in tests:
    print(f"'{t}' ->", uhrzeit_umwandeln(t))

'''

# Nur mit if

def uhrzeit_umwandeln(text):
    zeit=[]
    zeichen= ":"
    if zeichen in text:
        text= text.split(":")
    else:
        return False

    if len(text) != 2:
        return False
    
    if text[0].isnumeric() and text[1].isnumeric():
        stunden= int(text[0])
        minuten= int(text[1])
    else:
        return False
   
    if 0 <= stunden <= 23 and 0 <= minuten <= 59:
        return[stunden, minuten]
    else:
        return False
   
      


tests = ['07:45', '23:59', '00:00', '24:00', '12:60', 'zwölf', '12-30', '', '12:3a', '7:45', '12:30:00', ' 7:45']
for t in tests:
    print(f"'{t}' ->", uhrzeit_umwandeln(t))

