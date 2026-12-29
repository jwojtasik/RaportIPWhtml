"""Buduje raport HTML.

    python build.py                  -> dist/index.html (działa bez internetu)
    python build.py --cdn            -> mniejszy plik, Plotly pobierane z sieci
    python build.py -o raport.html   -> inna ścieżka wyniku
"""
import argparse
from pathlib import Path

from raport import config
from raport.data import load_data
from raport.render import render_report


def main():
    parser = argparse.ArgumentParser(description="Buduje raport HTML z danych w Excelu.")
    parser.add_argument("-d", "--data", type=Path, default=config.DATA_FILE, help="plik Excel z danymi")
    parser.add_argument("-o", "--output", type=Path, default=config.OUTPUT_FILE, help="plik wynikowy")
    parser.add_argument("--cdn", action="store_true", help="pobieraj Plotly z CDN zamiast osadzać")
    args = parser.parse_args()

    html = render_report(load_data(args.data), cdn=args.cdn)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(html, encoding="utf-8")
    print(f"Zapisano {args.output} ({args.output.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
