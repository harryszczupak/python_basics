import time
grade = int(input("Podaj ocene: "))
if grade >= 91:
    print("ocena 5")
elif grade >= 81:
    print("ocena 4.5")
elif grade >= 71:
    print("ocena 4")
elif grade >= 61:
    print("ocena 3.5")
elif grade >= 51:
    print("ocena 3")
else:
    print("ocena 2")
print("dzieki")
age = int(input("Podaj wiek: "))
height = int(input("Podaj wzrost w cm: "))
permision = (input("Czy jest zgoda: "))

if height >= 140 and (age >= 18 or permision.lower() == 'tak'):
    print("Mozesz wejsc")
else:
    print("Nie mozesz wejsc")
from time import sleep

licznik = 5
while licznik > 0:
    print(licznik)
    sleep(1)
    licznik -= 1
print("start")
while True:
    value = input("Wprowadz slowo: ")
    print(value)
    if(value == "stop"):
        break
while True:
    value = input("Podaj komende: ")
    if value == "stop":
        break
    elif value.startswith("#"):
        continue
    print(value)
word = input("wprowadz slowo: ")
ilosc_samoglosek = 0
samogloski = ['a','e','i','o','u']
for literka in word.lower():
    if literka in samogloski:
        ilosc_samoglosek += 1
print(ilosc_samoglosek)
for i in range(10):
  print(f"To jest powtórzenie numer: {i +1}")
for i in range(101):
    if i == 0:
        continue
    if i % 3 == 0 and i % 5 == 0:
        print("fizzbuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
dane_pracownika = {"imie":'Jan','miasto':'radom'}
def generuj_raport(imie,miasto):
    print("imie:",imie)
    print("miasto:",miasto)
def pokaz(a,b,c,d):
    print("imie:",a)
    print("miasto:",b)
    print("miasto:",c)
    print("miasto:",d)
miasto = [1,2,3,4]
pokaz(*miasto)

def dekorator(funkcja):
    def wrapper(*args, **kwargs):
        print('Start')
        wynik = funkcja(*args, **kwargs)
        print('End')
        return wynik
    return wrapper

@dekorator
def moja_funckja(dane_pracownika):
    print(f'moja funkcja dziala {dane_pracownika}')
moja_funckja({"imie":"nazwisko",'miasto':'radom'})

def czas(funkcja):
    def wrapper(*args, **kwargs):
        start = time.time()
        wynik = funkcja(*args, **kwargs)
        end = time.time()
        print(f'Czas {end-start}')
        return wynik
    return wrapper
@czas
def wyswietl():
    time.sleep(5)
wyswietl()
def licz_do_trzech():
    yield 1
    yield 2
    yield 3
gen = licz_do_trzech()
for x in gen:
    print(x)
def fibonacci(n):
    a,b = 0,1
    for i in range(n):
        yield a
        a,b = b,a+b

gen1 = fibonacci(10)
for i in gen1:
    print(i)
def finbonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return finbonacci(n-1) + finbonacci(n-2)
print(finbonacci(10))
def silnia(n):
    if n == 0:
        return 1
    else:
        return n * silnia(n-1)

print(silnia(10))
moja_lista = [1,2,3,4,5,6,7,8,9,10]
list_1 = map(lambda x:x +1,moja_lista )
list_2 = list(filter(lambda x:x%2==0,moja_lista))

print(list_2)
def splaszczList(lista):
    splaszczona = []
    for item in lista:
        if isinstance(item, list):
            splaszczona.extend(splaszczList(item))
        else:
            splaszczona.append(item)
    return splaszczona

zagzniezdzona = [1,[2,3],4,[5,6],7]
wynik = splaszczList(zagzniezdzona)
print(wynik)

def znajdz(konfig,klucz):
    for k,v in konfig.items():
        if klucz == k:
            return v
        if isinstance(v,dict):
            wynik = znajdz(v,klucz)

            if wynik is not None:
                return wynik
    return None


konfiguracja = {
    "uzytkownik": "admin",
    "baza_danych": {
        "host": "localhost",
        "port": 5432,
        "credentials": {
            "user": "db_user",
            "password": "secret_password"
        }
    }
}
wynik = znajdz(konfiguracja,'baza_danych')
print(wynik)