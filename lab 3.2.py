# zad 1
Moja_lista = [1, 17, 3, 5, 3, 4, 86, 90, 2, 21]

print("Pierwszy element:", Moja_lista[0])
print("Ostatni element:", Moja_lista[-1])
print("Długość listy:", len(Moja_lista))
print("Największa wartość:", max(Moja_lista))
print("Najmniejsza wartość:", min(Moja_lista))
print("Suma elementów:", sum(Moja_lista))
print("Posortowana kopia:", sorted(Moja_lista))

Moja_lista.append(6)
print("Po append(6):", Moja_lista)

Moja_lista.insert(2, 5)
print("Po insert(2, 5):", Moja_lista)

usuniety = Moja_lista.pop()
print("Usunięty przez pop():", usuniety)
print("Lista po pop():", Moja_lista)

Moja_lista.remove(3)
print("Po remove(3):", Moja_lista)

Moja_lista.reverse()
print("Po reverse():", Moja_lista)

Moja_lista.sort()
print("Po sort():", Moja_lista)

# Wycinki i łączenie
print("Od początku do 4:", Moja_lista[:4])
print("Od 3 do końca:", Moja_lista[3:])
print("Od 1 do 7 co 2:", Moja_lista[1:7:2])
print("Odwrócenie wycinkiem:", Moja_lista[::-1])

inna_lista = [100, 200]
Moja_lista.extend(inna_lista)
print("Po extend:", Moja_lista)

polaczona = Moja_lista + [999]
print("Połączenie +:", polaczona)

powielona = inna_lista * 3
print("Powielona * 3:", powielona)

Moja_lista.clear()
print("Po clear():", Moja_lista)


# zad 2
imiona = ["Kasia", "Adam", "Zosia", "Bartek"]

# 2a Posortuj alfabetycznie i wyświetl
imiona.sort()
print("a) Posortowane:", imiona)

# 2b Dodaj na końcu dwie osoby i pobierz ostatnią poleceniem pop()
imiona.append("Marek")
imiona.append("Ewa")
ostatnia = imiona.pop()
print("b) Pobrana osoba:", ostatnia)
print("Lista po pop:", imiona)

# 2c Na pozycji 3 dodaj jeszcze jedną osobę (indeks 2 to trzecia pozycja)
imiona.insert(2, "Tomek")
print("c) Po dodaniu na 3 pozycji:", imiona)

# 2d Odwróć kolejność na liście i zdubluj ją
imiona.reverse()
imiona = imiona * 2
print("d) Odwrócona i zdublowana:", imiona)


# zad 3
# 3a
imie = input("Podaj imię: ")
print("Witaj", imie)

# 3b
wiek = input("Podaj wiek: ")
print("Twój wiek to:", wiek)

# 3c
imie = input("Podaj imię: ")
nazwisko = input("Podaj nazwisko: ")
inicjaly = imie[0].upper() + "." + nazwisko[0].upper() + "."
print("Inicjały:", inicjaly)

# 3d
lancuch = input("Podaj łańcuch znaków: ")
print(lancuch * 5)

# 3e
lancuch1 = input("Podaj pierwszy łańcuch: ")
lancuch2 = input("Podaj drugi łańcuch: ")
lancuch3 = lancuch1 + lancuch2
print("Połączone:", lancuch3)

# 3f
s1 = input("Podaj pierwszy łańcuch: ")
s2 = input("Podaj drugi łańcuch: ")
polowa_s1 = len(s1) // 2
polowa_s2 = len(s2) // 2
s3 = s1[:polowa_s1] + s2[polowa_s2:]
print("Połówki:", s3)


# zad 5
dni_tygodnia = ("Poniedziałek", "Wtorek", "Środa", "Czwartek", "Piątek", "Sobota", "Niedziela")
print(dni_tygodnia)


# zad 6
owoce = ('jabłko', 'banan', 'gruszka', 'banan', 'banan', 'malina')
ile_bananow = owoce.count('banan')
print("Liczba wystąpień słowa 'banan':", ile_bananow)


# zad 7
moja_krotka = (10, 2, 6, 6, 9, 13, 0, 1)
pomocnicza_lista = list(moja_krotka)
pomocnicza_lista.sort()
posortowana_krotka = tuple(pomocnicza_lista)
print("Posortowana krotka:", posortowana_krotka)


# zad 8
stopnie = (
    "Szeregowy",
    "Kapral",
    "Sierżancie",
    "Porucznik",
    "Kapitan",
    "Major",
    "Pułkownik",
)

ilosc_stopnii = len(stopnie)
Major_index = stopnie.index("Major")
Pulkownik_wstepowanie = "Pułkownik" in stopnie

print(ilosc_stopnii)
print(Major_index)
print(Pulkownik_wstepowanie)


# zad 9
lista_zakupow = {
    "chleb": 4.50,
    "mleko": 3.80,
    "masło": 7.20,
    "jajka": 11.00,
    "ser": 9.50
}

print("Lista zakupów:", lista_zakupow)
suma_wydatkow = sum(lista_zakupow.values())
print("Suma wydatków:", suma_wydatkow, "zł")