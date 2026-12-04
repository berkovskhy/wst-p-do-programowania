
print ("beginning")

print ("zad 1")

punkty=int(input("podaj liczbe punktow"))

if punkty > 80:
    print ("zaliczone w terminie 0")
elif punkty >=50:
    print ("popraw wynik")
else:
    print ("popraw egzamin")

#####

print ("zad 2")

x=90
y=50
z=12
if x > y:
    x, y = y, x

if y > z:
    y, z = z, y

if x > y:
    x, y = y, x

print(x, y, z)

#####

print ("zad 3")

nazwa_pliku = 'raport_maj.xlsx'
if nazwa_pliku.endswith('.xlsx'):
    print("tak")
else:
    print("nie")

print ("zad 5A")

plik = open(r"C:\Users\Książę Nilfgardu\Downloads\wst-p-do-programowania\notowania_gieldowe.txt", "r", encoding="utf-8")
for linia in plik:
    print(linia)
plik.close()

print ("zad 5B")

plik = open("notwania_gieldowe.txt", "a", encoding="utf-8")
plik.write("\nALR, 113")
plik.close()

plik = open("notwania_gieldowe.txt", "r", encoding="utf-8")
for linia in plik:
    print(linia)
plik.close()

print ("zad 6")

litera = input("Podaj literę: ")

if litera.isupper():
    print("Litera jest duża")
elif litera.islower():
    print("Litera jest mała")
else:
    print("To nie jest pojedyncza litera")

print ("zad 7")

Hasło = 'pk47!jy0893'

if len(Hasło) == 11 and "!" in Hasło:
    print("Hasło jest poprawne")
else:
    print("Hasło jest nie poprawne")

print ("zad 8")

text = 'Studiuje-Informatykę'

pierwsze_trzy = text[:3]
ostatnie_dwa = text[-2:]

print(pierwsze_trzy)
print(ostatnie_dwa)




