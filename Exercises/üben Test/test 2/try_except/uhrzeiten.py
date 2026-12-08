def uhrzeit_umwandeln(text):



tests = ['07:45', '23:59', '00:00', '24:00', '12:60', 'zwölf', '12-30', '', '12:3a', '7:45', '12:30:00', ' 7:45']
for t in tests:
    print(f"'{t}' ->", uhrzeit_umwandeln(t))