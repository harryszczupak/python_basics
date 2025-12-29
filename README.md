# 🐍 Python Learning Lab + 🌐 Web Path Scanner

To repozytorium zawiera dwa projekty napisane w Pythonie:
1️⃣ zbiór przykładów pokazujących zarówno podstawy, jak i bardziej zaawansowane funkcje języka  
2️⃣ wielowątkowy skaner ścieżek stron internetowych

Całość ma charakter edukacyjno-praktyczny — pokazuje realne zastosowania Pythona w różnych sytuacjach 🚀

---

## 📁 Zawartość repozytorium

### ✔️ 1️⃣ Plik — Python Basics
Plik demonstruje kluczowe możliwości Pythona od najprostszych konstrukcji po elementy zaawansowane.

#### 🔧 Funkcjonalności:
- 🧠 Instrukcje warunkowe
  - przeliczanie ocen
  - logika wejścia na podstawie wieku, wzrostu i zgody
- 🔁 Pętle
  - `while`
  - `for`
  - `break` / `continue`
  - klasyczny **FizzBuzz**
- ⏳ Praca z czasem
  - odliczanie
  - mierzenie czasu działania funkcji
- 🔤 Operacje na tekście
  - liczenie samogłosek
- 🧩 Funkcje
  - argumenty pozycyjne i słownikowe
  - rozpakowywanie list `*args`
- 🎯 Dekoratory
  - logowanie `Start / End`
  - mierzenie czasu działania
- ♻️ Rekurencja
  - silnia
  - ciąg Fibonacciego
- ⚙️ Generatory
  - własne generatory
  - generator Fibonacciego
- 🧰 Funkcje wyższego rzędu
  - `map()`
  - `filter()`
- 🗂️ Listy zagnieżdżone
  - funkcja spłaszczająca listę
- 🧱 Słowniki zagnieżdżone
  - wyszukiwanie klucza w strukturze wielopoziomowej

Ten plik świetnie nadaje się do nauki Pythona i utrwalania wiedzy.

---

### 🌐 2️⃣ Plik — Web Path Scanner

Drugi plik to prosty, ale skuteczny skaner ścieżek (directories/paths) dla stron internetowych.

#### 🧭 Jak działa?
1️⃣ użytkownik podaje domenę  
2️⃣ program odczytuje listę ścieżek z `wordlist.txt`  
3️⃣ wysyła zapytania HTTP i sprawdza odpowiedzi  
4️⃣ wypisuje:
- wszystkie testowane adresy
- znalezione zasoby (czyli te, które nie zwracają błędu 404)

---

## ⚙️ Technologie i narzędzia
- `requests` — obsługa zapytań HTTP
- `ThreadPoolExecutor` — wielowątkowość → szybkie skanowanie
- obsługa wyjątków — stabilność działania
- własny nagłówek `User-Agent`

---

## ▶️ Uruchomienie skanera

### 1️⃣ Instalacja wymaganej biblioteki
```bash
pip install requests
