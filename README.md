# Aplikacja internetowa do zarządzania książkami

## Autorzy projektu
- Liudmyla Ruda 77285
- Anna Busko 77297

Projekt zespołowy realizowany w ramach przedmiotu:  
**Wprowadzenie do technologii internetowych**


## Opis projektu

Aplikacja webowa umożliwiająca zarządzanie listą książek.  
Użytkownik może dodawać, przeglądać, edytować oraz usuwać książki, a także wyszukiwać i filtrować je według kategorii.

Projekt został wykonany jako prosta aplikacja CRUD i stanowi podstawę do dalszej rozbudowy w przyszłości (np. autorzy, komentarze, oceny, system użytkowników).

## Funkcjonalności

- Dodawanie książek (tytuł, autor, opis, kategoria, rok, okładka)
- Wyświetlanie listy książek
- Wyświetlanie szczegółów książki
- Wyszukiwanie książek
- Filtrowanie według kategorii
- Edycja książek
- Usuwanie książek
- Dodawanie obrazów (okładek książek)

## Technologie

- Python (Flask)
- SQLite
- HTML5
- CSS3
- JavaScript (Fetch API)
- Jinja2
- Font Awesome

## Wersja online

Aplikacja została wdrożona na platformie Render i jest dostępna pod adresem:
https://project-0vuh.onrender.com

##  Uruchomienie lokalne

### 1. Klonowanie repozytorium
Bash
git clone https://github.com/lruda1/project.git
cd project

### 2. Konfiguracja środowiska
Utwórz i aktywuj wirtualne środowisko:

Windows:
Bash
python -m venv venv
venv\Scripts\activate

Mac / Linux:
Bash
python -m venv venv
source venv/bin/activate

### 3. Instalacja zależności
Bash
pip install -r requirements.txt

### 4. Uruchomienie aplikacji
Bash
python app.py
Aplikacja będzie dostępna pod adresem: http://127.0.0.1:5001

### Cel projektu

Celem projektu było praktyczne zastosowanie wiedzy z zakresu:
Tworzenia aplikacji webowych typu Full-Stack.
Pracy z frameworkiem Flask.
Komunikacji frontend–backend przy użyciu JSON/Fetch API.
Projektowania i obsługi baz danych SQLite.
Wdrażania aplikacji w chmurze (platforma Render).

### Plany rozwoju

- Możliwość oceniania książek.
- System komentarzy.
- Rozbudowany system kategorii.
- Profile użytkowników.
- Logowanie i rejestracja.
