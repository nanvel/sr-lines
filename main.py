import datetime
import json
from pathlib import Path

import typer

app = typer.Typer()
root_path = Path(__file__).parent


@app.callback()
def callback():
    """sr-lines: Supports and resistances for Binance USDⓈ Futures."""


@app.command()
def stats():
    symbols_count = 0
    areas_count = 0
    first_edit = None
    last_edit = None
    for p in (root_path / "data").glob("*.json"):
        symbols_count += 1
        with p.open("r") as f:
            data = json.load(f)
        areas_count += len(data["areas"])
        for area in data["areas"]:
            added_at = area["added_at"]
            if first_edit is None or added_at < first_edit:
                first_edit = added_at
            if last_edit is None or added_at > last_edit:
                last_edit = added_at

    typer.echo(f"Symbols: {symbols_count}")
    typer.echo(f"Areas: {areas_count}")
    typer.echo(f"First edit: {datetime.datetime.fromtimestamp(first_edit, tz=datetime.timezone.utc)}")
    typer.echo(f"Last edit: {datetime.datetime.fromtimestamp(last_edit, tz=datetime.timezone.utc)}")


if __name__ == "__main__":
    app()
