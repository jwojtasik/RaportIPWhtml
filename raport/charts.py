"""Wykresy Plotly budowane w Pythonie; HTML dostaje gotową definicję JSON."""
import plotly.graph_objects as go

from . import config
from .data import support_table


def _rgba(hex_color, alpha):
    r, g, b = (int(hex_color[i:i + 2], 16) for i in (1, 3, 5))
    return f"rgba({r},{g},{b},{alpha})"


def _wrap(text, width=30):
    """Łamie etykietę osi na wiersze, żeby zmieściła się obok wykresu."""
    lines = [""]
    for word in text.split():
        if lines[-1] and len(lines[-1]) + len(word) + 1 > width:
            lines.append("")
        lines[-1] = f"{lines[-1]} {word}".strip()
    return "<br>".join(lines)


def radar_chart(data):
    support = support_table(data)
    questions = list(support.index)
    fig = go.Figure()
    for country, color in config.COUNTRY_COLORS.items():
        values = support[country].dropna()  # brak danych = brak punktu, nie 0%
        closed = list(values.index) + list(values.index[:1])
        fig.add_trace(go.Scatterpolar(
            r=[float(values[q]) for q in closed],
            theta=closed,
            name=country,
            mode="lines+markers",
            fill="toself",
            fillcolor=_rgba(color, 0.18),
            line=dict(color=color, width=2),
            marker=dict(color=color, size=8),
            hoveron="points",
            hovertemplate=(f"<b>{country}</b><br>%{{theta}}<br>"
                           "Supportive answer: %{r:.0%}<extra></extra>"),
        ))
    fig.update_layout(
        template="plotly_white",
        height=640,
        margin=dict(l=60, r=60, t=90, b=60),
        font=dict(family="system-ui, 'Segoe UI', Roboto, Arial, sans-serif",
                  size=13, color="#31333f"),
        legend=dict(orientation="h", x=0.5, xanchor="center", y=1.16, yanchor="bottom"),
        polar=dict(
            radialaxis=dict(range=[0, 1], angle=180 / len(questions), tickangle=0,
                            tickvals=[0.25, 0.5, 0.75, 1], tickformat=".0%",
                            showline=False, gridcolor="#e3e4ea",
                            tickfont=dict(size=11, color="#6b6d7a")),
            angularaxis=dict(
                type="category", categoryorder="array", categoryarray=questions,
                tickmode="array", tickvals=questions, gridcolor="#e3e4ea",
                ticktext=[f"{i}. {_wrap(q)}" for i, q in enumerate(questions, 1)],
            ),
        ),
    )
    return fig
