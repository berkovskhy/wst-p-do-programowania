# zad 1
paliwo = 100
paliwo_zuzyte_na_s = 10
czas = 0

while paliwo > 0:
    print("Pozostało paliwa:", paliwo, "litrów, czas lotu:", czas, "s")
    paliwo = paliwo - paliwo_zuzyte_na_s
    czas = czas + 1

print("Koniec lotu.")

# zad 2
znalezione = 0
liczba = 2

while znalezione < 10:
    czy_pierwsza = True
    dzielnik = 2

    while dzielnik < liczba:
        if liczba % dzielnik == 0:
            czy_pierwsza = False
            break
        dzielnik = dzielnik + 1

    if czy_pierwsza == True:
        znalezione = znalezione + 1
        if znalezione < 10:
            print(liczba, end=",")
        else:
            print(liczba)

    liczba = liczba + 1

# zad 3
ulice = ["Jagodowa", "Lipowa", "Kwiatowa", "Kasztanowa", "Polna"]

for ulica in ulice:
    for blok in range(1, 6):
        for lokal in range(1, 11):
            print("ul.", ulica, str(blok) + "/" + str(lokal))


# zad 5
lista_liczb = []
for i in range(80, -1, -4):
    lista_liczb.append(i)

print(lista_liczb)

# zad 6
while True:
    liczba = int(input("Podaj liczbę całkowitą: "))
    if liczba < 0:
        print("Podano liczbę ujemną. Koniec pętli.")
        break

# zad 8
tekst = "Python jest super"

print("Zerowy:", tekst[0])
print("Ostatni:", tekst[-1])
print("Co drugi od zerowego:", tekst[0::2])
print("Co trzeci od pierwszego:", tekst[1::3])
print("Od dziesiątego do ostatniego:", tekst[10:])
print("Od końca do początku:", tekst[::-1])

# zad 9
# 9.1
imie = input("Podaj swoje imię: ")
print("Witaj", imie)

# 9.2
wiek = input("Podaj swój wiek: ")
print("Twój wiek to:", wiek)

# 9.3
imie = input("Podaj imię: ")
nazwisko = input("Podaj nazwisko: ")
inicjaly = imie[0] + "." + nazwisko[0] + "."
print("Twoje inicjały:", inicjaly)

# 9.4
lancuch = input("Podaj dowolny tekst: ")
print(lancuch * 5)

# 9.5
tekst1 = input("Podaj pierwszy tekst: ")
tekst2 = input("Podaj drugi tekst: ")
tekst3 = tekst1 + tekst2
print("Połączone teksty:", tekst3)

# podpunkt 6 (dokończenie z lab 3.2 - pierwsza połowa 1. i druga połowa 2.)
t1 = input("Podaj pierwszy tekst: ")
t2 = input("Podaj drugi tekst: ")
polowa1 = len(t1) // 2
polowa2 = len(t2) // 2
t3 = t1[:polowa1] + t2[polowa2:]
print("Wynik połączenia połów:", t3)