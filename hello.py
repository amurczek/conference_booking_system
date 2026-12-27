"""Skrypt powitalny: sprawdza, czy środowisko działa."""

import sys

from rich.console import Console
from rich.table import Table

console = Console()

MEETING_ROOMS = [
    ("Sequoia", "77 m²", "60", "teatralne"),
    ("Sala Balowa", "2000 m²", "800", "bankietowe"),
    ("Hazel", "150 m²", "50", "szkolne"),
    ("Maple", "56 m²", "40", "teatralne"),
]

def main() -> None:
    in_venv = sys.prefix != sys.base_prefix
    console.print(f"[bold green]Działa![/] Python {sys.version.split()[0]}")

    if in_venv:
        console.print("Środowisko wirtualne: [green]aktywne[/] ✅")
    else:
        console.print("Środowisko wirtualne: [red]nieaktywne[/] ❌")

    table = Table(title="Sale konferencyjne")
    table.add_column("Nazwa")
    table.add_column("Powierzchnia")
    table.add_column("Pojemność")
    table.add_column("Ustawienie", style="cyan")

    for name, area, capacity, layout in MEETING_ROOMS: #Pętla for pozwala wielokrotnie wykonywać tę samą czynność dla kolejnych elementów listy. Nie musimy ręcznie dodawać każdego wiersza tabeli.
        table.add_row(name, area, capacity, layout)
    
    console.print(table) #Wyświetlenie tabeli

if __name__ == "__main__": #jeżeli uruchamiamy ten plik bezpośrednio, wykonaj funkcję main().
    main()
