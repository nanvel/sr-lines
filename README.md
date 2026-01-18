# Support and Resistance areas for Binance USDⓈ Futures

Stats:
- symbols: 621
- areas: 27876
- first edit: 2024-07-06 10:16:34+00:00
- last edit: 2026-01-18 04:38:42+00:00

The data has been entered manually using [TradingView charting library](https://www.tradingview.com/advanced-charts/)
and a simple automation (suggestions and notifications).

## Content

The `data` folder contains a `.json` file for each symbol tracked.
e.g. `data/btcusdt.json` for `BTCUSDT` symbol.

```json
{
  "symbol": "BTCUSDT",
  "is_active": true,
  "areas": [
    {
      "key": "05c7b9",
      "type": "support",
      "t0": 1703116800,
      "a0": "0",
      "b0": "50362.5",
      "a1": "0",
      "b1": "49637.5",
      "added_at": 1720363413,
      "removed_at": 1722854540
    },
    {
      "key": "83e8c0",
      "type": "resistance",
      "t0": 1709078400,
      "a0": "0",
      "b0": "64740.3",
      "a1": "0",
      "b1": "63859.7",
      "added_at": 1720363413,
      "removed_at": 1721110351
    }
  ]
}
```

`is_active` - is the symbol was still traded when the file was generated.
`key` - unique identifier of the area.
`type` - either `support` or `resistance`.
`t0` - unix timestamp of the area start on a chart.
`a0`, `b0`, `a1`, `b1` - allows to find the area top and bottom at a specific time.
`added_at` - unix timestamp when the area was added to the database.
`removed_at` - unix timestamp when the area was removed (where the area ends on a chart).

Each area consists of top and bottom lines:
```text
y0 = a0 * t + b0
y1 = a1 * t + b1
```

## Usage example

```python
import json
from dataclasses import dataclass
from pathlib import Path
from datetime import datetime
from decimal import Decimal
from pprint import pp


@dataclass
class Area:
    type: str
    t0: int
    a0: Decimal
    b0: Decimal
    a1: Decimal
    b1: Decimal
    added_at: int
    removed_at: int | None

    def top(self, dt: datetime) -> Decimal:
        ts = round(dt.timestamp())
        if self.b0 > self.b1:
            return self.a0 * ts + self.b0
        else:
            return self.a1 * ts + self.b1

    def bottom(self, dt: datetime) -> Decimal:
        ts = round(dt.timestamp())
        if self.b0 < self.b1:
            return self.a0 * ts + self.b0
        else:
            return self.a1 * ts + self.b1


class SRClient:
    def __init__(self, root_path: Path):
        self._root_path = root_path

    def symbols(self) -> list[str]:
        return sorted(
            p.stem.upper()
            for p in self._root_path.glob("*.json")
            if p.is_file()
        )

    def areas(self, symbol: str) -> list[Area]:
        with (self._root_path / (symbol.lower() + ".json")).open(encoding="utf-8") as f:
            data = json.load(f)
            return [
                Area(
                    type=i["type"],
                    t0=i["t0"],
                    a0=Decimal(i["a0"]),
                    b0=Decimal(i["b0"]),
                    a1=Decimal(i["a1"]),
                    b1=Decimal(i["b1"]),
                    added_at=i["added_at"],
                    removed_at=i["removed_at"],
                )
                for i in data["areas"]
            ]


def main():
    paapi = SRClient(root_path=Path(__file__).parent / "data")
    pp(paapi.symbols()[:5])
    areas = paapi.areas("BTCUSDT")[:5]
    pp(areas)

    dt = datetime.strptime("2026-01-01", "%Y-%m-%d")
    pp(areas[0].top(dt))
    pp(areas[0].bottom(dt))


if __name__ == "__main__":
    main()
```

## Disclaimer

The data is provided for educational and research purposes only.

- Not financial advice - Do not use this data as the basis for investment decisions
- No warranties - Data is provided "as is" without guarantees of accuracy, completeness, or timeliness
- No liability - The provider is not responsible for any losses or damages from using this data
