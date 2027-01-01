# Conference Booking System – rezerwacja sal

## Opis projektu

Aplikacja webowa do zarządzania rezerwacjami sal konferencyjnych w hotelu, inspirowana doświadczeniem zawodowym w DoubleTree by Hilton Warsaw.

## Cel aplikacji

Usprawnienie procesu wyszukiwania sal konferencyjnych oraz zarządzania rezerwacjami wydarzeń.

## Planowane funkcjonalności

Przeglądanie dostępnych sal konferencyjnych.

Sprawdzanie dostępności sal w wybranym terminie.

Filtrowanie sal według liczby uczestników, ustawienia i wyposażenia.

Tworzenie, edytowanie i anulowanie rezerwacji.

Zarządzanie bazą klientów.

## Planowane modele

MeetingRoom – sala konferencyjna.

RoomLayout – ustawienie sali.

Client – klient.

Booking – rezerwacja.

EventType – rodzaj wydarzenia.

Equipment – wyposażenie.

## Technologie

- [Python](https://www.python.org/): język programowania
- [Django](https://www.djangoproject.com/): framework webowy (**od labu 3**)
- [git](https://git-scm.com/) i [GitHub](https://github.com/): kontrola wersji

## Autorka

Anastazja Marecka

Uniwersytet SWPS – Psychologia i Informatyka

Przedmiot: Projektowanie aplikacji webowych

## Plan rozwoju aplikacji

- Wyświetlanie listy sal konferencyjnych.
- Filtrowanie sal według liczby uczestników.
- Sprawdzanie dostępności sal.
- Tworzenie i anulowanie rezerwacji.

## Uruchomienie projektu

1. Utwórz środowisko wirtualne:
   ```bash
   python -m venv .venv
   ```

2. Aktywuj środowisko w terminalu CMD:
   ```bash
   .venv\Scripts\activate.bat
   ```

3. Zainstaluj wymagane biblioteki:
   ```bash
   pip install -r requirements.txt
   ```

4. Wykonaj migracje bazy danych:
   ```bash
   python manage.py migrate
   ```

5. Utwórz konto administratora:
   ```bash
   python manage.py createsuperuser
   ```

6. Uruchom serwer Django:
   ```bash
   python manage.py runserver
   ```

7. Otwórz aplikację w przeglądarce:
   - Strona główna: http://127.0.0.1:8000/
   - Panel administracyjny: http://127.0.0.1:8000/admin/