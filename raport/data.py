"""Wczytanie Excela i wyznaczenie wszystkich wartości pokazywanych w raporcie."""
import re

import pandas as pd

from . import config

REQUIRED_COLUMNS = ["Pytanie", "Kraj", "Tak", "Pełna treść", "Opis", "Source"]


def plain(text):
    """Zamienia <br /> i nadmiarowe białe znaki na pojedyncze spacje."""
    if pd.isna(text):
        return None
    return re.sub(r"\s+", " ", re.sub(r"<br\s*/?>", " ", str(text))).strip()


def percent(value):
    return "n/a" if pd.isna(value) else f"{value:.0%}"


def load_data(path=config.DATA_FILE):
    data = pd.read_excel(path)
    data.columns = [str(c).strip() for c in data.columns]
    missing = [c for c in REQUIRED_COLUMNS if c not in data.columns]
    if missing:
        raise ValueError(f"Brak kolumn w {path}: {', '.join(missing)}")

    data["Kraj"] = data["Kraj"].str.strip()
    absent = set(config.COUNTRY_COLORS) - set(data["Kraj"])
    if absent:
        raise ValueError(f"Brak danych dla krajów: {', '.join(sorted(absent))}")

    data["Tak"] = pd.to_numeric(data["Tak"])
    out_of_range = data["Tak"].notna() & ~data["Tak"].between(0, 1)
    if out_of_range.any():
        rows = [int(i) + 2 for i in data.index[out_of_range]]
        raise ValueError(f'Kolumna "Tak" musi być w zakresie 0-1; wiersze: {rows}')

    data["Etykieta"] = data["Pytanie"].map(plain)
    # "Should society accept homosexuality?" występuje dwa razy (badania z 2019
    # i 2015-2016). Tak jak w wersji Streamlit, raport używa pierwszego.
    return data.drop_duplicates(["Kraj", "Etykieta"], keep="first").reset_index(drop=True)


def support_table(data):
    """Odsetek odpowiedzi wspierających: wiersze = pytania, kolumny = kraje."""
    table = data.pivot(index="Etykieta", columns="Kraj", values="Tak")
    return table.reindex(index=data["Etykieta"].unique(), columns=list(config.COUNTRY_COLORS))


def country_kpis(data, country):
    """Wskaźniki (ikona + procent + dymek) dla strony jednego kraju."""
    rows = data[data["Kraj"] == country].set_index("Etykieta")
    kpis = []
    for question, icon in config.KPIS:
        if question not in rows.index:
            raise ValueError(f'Brak pytania "{question}" dla kraju {country}')
        row = rows.loc[question]
        full = plain(row["Pełna treść"])
        kpis.append({
            "question": question,
            "icon": icon,
            "value": percent(row["Tak"]),
            "details": full or plain(row["Opis"]),
            "source": plain(row["Source"]),
        })
    return kpis


def questions_table(data):
    """Wiersze tabeli pod wykresem w sekcji Conclusion."""
    support = support_table(data)
    details = data.drop_duplicates("Etykieta").set_index("Etykieta")
    return [
        {
            "number": number,
            "question": question,
            "values": [percent(v) for v in support.loc[question]],
            "full_question": plain(details.loc[question, "Pełna treść"]) or "–",
            "description": plain(details.loc[question, "Opis"]) or "–",
            "source": plain(details.loc[question, "Source"]) or "–",
        }
        for number, question in enumerate(support.index, start=1)
    ]


def missing_data(data):
    """Braki danych według kraju, np. {"Bulgaria": [1, 2]} (numery pytań)."""
    support = support_table(data).reset_index(drop=True)
    gaps = {c: [int(i) + 1 for i in support.index[support[c].isna()]] for c in support}
    return {country: numbers for country, numbers in gaps.items() if numbers}
