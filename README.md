# LGBT and Refugee Rights in Europe – raport HTML

Raport w jednym pliku HTML. Python wczytuje Excela i wyznacza wszystkie wartości,
a HTML tylko je wyświetla.

## Budowanie

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python build.py
```

Wynik to `dist/index.html`. Plik otwiera się w przeglądarce bez serwera i bez internetu.
`python build.py --cdn` tworzy znacznie mniejszy plik, ale wykres wymaga wtedy internetu.

## Struktura

```
build.py                  uruchamia budowanie
data/                     Excel z danymi
raport/
  config.py               kraje, kolory, wskaźniki, lista sekcji
  data.py                 wczytanie danych i obliczenia
  charts.py               wykres radarowy (Plotly)
  render.py               złożenie całości w jeden plik
templates/
  base.html               układ strony i agenda
  macros.html             rząd wskaźników
  sections/*.html         teksty poszczególnych sekcji
static/                   CSS, JavaScript, grafiki
tests/                    testy obliczeń i budowania
.github/workflows/        budowanie i publikacja na GitHub Pages
```

## Co gdzie zmienić

| Zmiana | Plik |
|---|---|
| Dane | `data/Pytania raport.xlsx` |
| Tekst sekcji | `templates/sections/<sekcja>.html` |
| Wskaźniki i ikony na stronach krajów | `KPIS` w `raport/config.py` |
| Kolory krajów | `COUNTRY_COLORS` w `raport/config.py` |
| Nowa sekcja | wpis w `SECTIONS` oraz plik w `templates/sections/` |
| Wygląd | `static/style.css` |

Po każdej zmianie uruchom ponownie `python build.py`.

## Publikacja na GitHub Pages

W repozytorium: **Settings → Pages → Source: GitHub Actions**. Od tej pory każdy push
do `main` lub `master` uruchamia testy, buduje raport i publikuje go. Folder `dist/`
nie trafia do repozytorium.

## Testy

```bash
pip install -r requirements-dev.txt
python -m pytest
```
