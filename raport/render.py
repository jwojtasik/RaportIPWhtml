"""Złożenie szablonów, danych, stylów i grafik w jeden plik HTML."""
import base64
import mimetypes

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from markupsafe import Markup
from plotly.offline import get_plotlyjs, get_plotlyjs_version

from . import charts, config
from . import data as d


def _image(name):
    """Osadza grafikę w HTML jako data URI."""
    path = config.IMG_DIR / name
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode('ascii')}"


def build_context(data):
    """Wszystkie wartości przekazywane do szablonów. HTML sam nic nie liczy."""
    return {
        "report_title": config.REPORT_TITLE,
        "accent_color": config.ACCENT_COLOR,
        "sections": config.SECTIONS,
        "logos": config.LOGOS,
        "favicon": config.FAVICON,
        "countries": list(config.COUNTRY_COLORS),
        "kpis": {c: d.country_kpis(data, c) for c in config.COUNTRY_COLORS},
        "questions": d.questions_table(data),
        "missing": d.missing_data(data),
        # "<" zapisane jako \u003c, żeby treść z Excela nie zamknęła znacznika <script>
        "radar_json": Markup(charts.radar_chart(data).to_json().replace("<", "\\u003c")),
    }


def render_report(data, cdn=False):
    env = Environment(
        loader=FileSystemLoader([config.TEMPLATES_DIR, config.STATIC_DIR]),
        autoescape=True, undefined=StrictUndefined, trim_blocks=True, lstrip_blocks=True,
    )
    env.globals["image"] = _image
    env.globals["inline"] = lambda name: Markup(
        (config.STATIC_DIR / name).read_text(encoding="utf-8"))
    return env.get_template("base.html").render(
        **build_context(data),
        plotly_js=None if cdn else Markup(get_plotlyjs()),
        plotly_version=get_plotlyjs_version(),
    )
