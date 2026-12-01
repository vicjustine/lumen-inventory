# lumen-inventory

Inventory count audit. Compares what was counted on the floor against what the
system holds, and values the variance.

`audit.py` carries the logic so it can be imported and tested on its own;
`audit.ipynb` is a thin notebook over it. A variance worth more than
`TOLERANCE_VALUE` (£50.00) is flagged rather than absorbed.

## Data

| File | What it holds |
|---|---|
| `data/counts.csv` | sku, location, counted, system |
| `data/valuation.csv` | unit value per sku |

## Running it

```
python report.py
```

Writes `audit-report.html`. Rows that cannot be typed — a non-numeric count, a
sku missing from the valuation — are rejected with an explicit reason rather
than silently dropped, so the rejected count and the audited count always add
up to the input count.
