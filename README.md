# Grafik Pracy

Generator grafiku pracy dla oddziału szpitalnego. Program automatycznie przydziela zmiany (D/N) pracownikom na podstawie zdefiniowanych ograniczeń i próśb, a wynik zapisuje do pliku Excel.

## Uruchomienie

```bash
python main.py
```

Plik `grafik_<miesiac>_<rok>.xlsx` zostanie wygenerowany w bieżącym katalogu.

## Struktura plików

```
├── main.py             # punkt wejścia
├── config.py           # stałe: pracownicy, miesiąc, style Excela
├── requests_data.py    # prośby pracowników i zamknięcia oddziału (aktualizowane co miesiąc)
├── scheduler.py        # algorytm zachłanny generujący grafik
├── grafik.py           # budowanie i formatowanie arkusza Excel
└── validator.py        # walidacja wygenerowanego grafiku
```

## Jak to działa

Program używa algorytmu zachłannego który iteruje po dniach miesiąca i przydziela zmiany według priorytetów:

1. Osoby z preferowanymi zmianami w danym dniu
2. Osoby z mniejszą liczbą nocek (dla wyrównania)
3. Osoby z mniejszą liczbą godzin (dla wyrównania)
4. Losowość (tiebreaker)

## Ograniczenia

**Stałe** (w `config.py`):
- Pn-Cz: 2 osoby na D, 2 na N
- Pt: 2 osoby na D, 1 na N
- Sb-Nd: 1 osoba na D, 1 na N
- Max 48h tygodniowo
- Max 2 nocki z rzędu
- Po nocce nie może być dniówki następnego dnia

**Miesięczne** (w `requests_data.py`):
- Dni wolne i urlopy pracowników
- Preferowane zmiany
- Zamknięcia oddziału

## Aktualizacja na nowy miesiąc

1. Zmień `month` i `year` w `config.py`
2. Zaktualizuj prośby pracowników w `requests_data.py`
3. Uruchom `python main.py`
