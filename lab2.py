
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

print("zad 3")

nazwa_pliku = 'raport_maj.xlsx'
if nazwa_pliku.endswith('.xlsx'):
    print("tak")
else:
    print("nie")





