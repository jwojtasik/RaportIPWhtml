"""Ustawienia raportu: ścieżki, sekcje, kraje, wskaźniki i kolory."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "Pytania raport.xlsx"
TEMPLATES_DIR = ROOT / "templates"
STATIC_DIR = ROOT / "static"
IMG_DIR = STATIC_DIR / "img"
OUTPUT_FILE = ROOT / "dist" / "index.html"

REPORT_TITLE = "LGBT and Refugee Rights in Europe"
ACCENT_COLOR = "#420773"

# Kolejność = kolejność rysowania na wykresie i kolumn w tabeli.
# Kraj w kluczu musi mieć taką samą nazwę jak w kolumnie "Kraj" w Excelu.
COUNTRY_COLORS = {
    "Germany": ACCENT_COLOR,
    "Poland": "#169e99",
    "Bulgaria": "#c2570c",
}

# Wskaźniki na stronach krajów: (treść z kolumny "Pytanie", ikona).
KPIS = [
    ("Acceptance of same-sex relationships", "pride.png"),
    ("Acceptance of homosexuals as neighbors", "neighborhood.png"),
    ("Opinion on same-sex couples as parents", "family.png"),
    ("Support for transgender people changing legal gender", "transgender.png"),
]

# Sekcje raportu: id = nazwa pliku w templates/sections/ i kotwica w adresie.
SECTIONS = [
    {"id": "introduction", "label": "Introduction", "icon": "🌈"},
    {"id": "germany", "label": "Germany", "icon": "🇩🇪"},
    {"id": "bulgaria", "label": "Bulgaria", "icon": "🇧🇬"},
    {"id": "poland", "label": "Poland", "icon": "🇵🇱"},
    {"id": "conclusion", "label": "Conclusion", "icon": "🏳️‍🌈"},
    {"id": "references", "label": "References", "icon": "📚"},
]

LOGOS = [
    ("logo_fundacji.png", "Foundation logo"),
    ("logo_uniwersytetu.png", "University logo"),
    ("erasmus.png", "Erasmus+ logo"),
]
FAVICON = "ikona_uniwersytetu.png"
