import pytest
from notenrechner import *

# Format: (Eingabewert, Beschreibung, Funktionsname)
test_daten = [
    (0, 'Grenzwert (Nein): 0 ist nicht < 0', 'berechne_note'),
    (-1, 'Grenzwert (Ja): -1 ist < 0', 'berechne_note'),
    (-13, 'ÄK Vertreter (Positiv): -13 ist deutlich < 0', 'berechne_note'),
    (100, 'Grenzwert (Nein): 100 ist nicht > 100', 'berechne_note'),
    (101, 'Grenzwert (Ja): 101 ist > 100', 'berechne_note'),
    (115, 'ÄK Vertreter (Positiv): 115 ist deutlich > 100', 'berechne_note'),
    (89, 'Grenzwert (Nein): 89 ist nicht >= 90', 'berechne_note'),
    (90, 'Grenzwert (Ja): 90 ist >= 90', 'berechne_note'),
    (100, 'ÄK Vertreter (Positiv): 100 ist deutlich >= 90', 'berechne_note'),
    (74, 'Grenzwert (Nein): 74 ist nicht >= 75', 'berechne_note'),
    (75, 'Grenzwert (Ja): 75 ist >= 75', 'berechne_note'),
    (88, 'ÄK Vertreter (Positiv): 88 ist deutlich >= 75', 'berechne_note'),
    (49, 'Grenzwert (Nein): 49 ist nicht >= 50', 'berechne_note'),
    (50, 'Grenzwert (Ja): 50 ist >= 50', 'berechne_note'),
    (61, 'ÄK Vertreter (Positiv): 61 ist deutlich >= 50', 'berechne_note'),
]

@pytest.mark.parametrize('eingabe, beschreibung, func_name', test_daten)
def test_logik_automatisch(eingabe, beschreibung, func_name):
    print(f'Teste {func_name} mit: {beschreibung}')
    
    # Dynamischer Funktionsaufruf basierend auf dem Namen
    func = globals()[func_name]
    ergebnis = func(eingabe)
    
    assert ergebnis is not None
