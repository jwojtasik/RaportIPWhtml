import pandas as pd
import pytest

from raport import config
from raport.charts import radar_chart
from raport.data import (country_kpis, load_data, missing_data, percent,
                         questions_table, support_table)
from raport.render import render_report


@pytest.fixture(scope="module")
def data():
    return load_data()


def test_kpi_matches_excel(data):
    raw = pd.read_excel(config.DATA_FILE)
    # Numery wierszy używane w pierwotnej wersji Streamlit.
    for country in config.COUNTRY_COLORS:
        rows = raw[raw["Kraj"] == country].reset_index(drop=True)
        expected = [f"{rows.loc[i, 'Tak']:.0%}" for i in (8, 2, 4, 9)]
        assert [k["value"] for k in country_kpis(data, country)] == expected


def test_each_question_once(data):
    assert support_table(data).index.is_unique
    assert len(questions_table(data)) == data["Etykieta"].nunique()


def test_missing_data_is_not_zero(data):
    assert percent(float("nan")) == "n/a"
    support = support_table(data)
    for trace in radar_chart(data).data:
        assert len(trace.r) == support[trace.name].notna().sum() + 1  # +1 domyka figurę
    assert set(missing_data(data)) == {c for c in support if support[c].isna().any()}


def test_html_is_self_contained(data):
    html = render_report(data)
    for section in config.SECTIONS:
        assert f'<section id="{section["id"]}"' in html
    assert '<script src=' not in html
    assert '<link rel="stylesheet"' not in html


def test_missing_column_is_reported(tmp_path):
    path = tmp_path / "zly.xlsx"
    pd.DataFrame({"Pytanie": ["x"], "Kraj": ["Poland"]}).to_excel(path, index=False)
    with pytest.raises(ValueError, match="Brak kolumn"):
        load_data(path)
