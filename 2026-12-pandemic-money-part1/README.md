# Same Printing Press, Different Outcome (Part 1 of 3)

Why the Fed's 2008 balance-sheet expansion did not cause inflation, and the 2020 one did.

**Author:** Ramiro Maldonado · FRED data through October 2026

## Files

| File | What it shows |
|---|---|
| `charts.py` | Downloads the data from FRED and generates the 5 charts |
| `chart1_same_tool_different_result.png` | Fed balance sheet vs. M2 in the 2008 and 2020 crises (start = 100) |
| `chart2_reserves_vs_deposits.png` | Change in bank reserves vs. bank deposits in the first 22 months of each crisis |
| `chart3_fiscal_transfers.png` | Government transfers to individuals, 2007–2023 |
| `chart4_money_growth_vs_inflation.png` | Annual M2 growth vs. CPI inflation, 2017–2026 |
| `chart5_saving_and_velocity.png` | Personal saving rate and velocity of M2, 2019–2023 |

## How to run

The script is written in Python and downloads every series directly from FRED (no API key needed). Run the file as a whole, not line by line.

**Option 1 — Google Colab (no installation needed):**
1. Go to https://colab.research.google.com and create a new notebook.
2. Upload `charts.py` using the file panel (folder icon on the left).
3. In a cell, run: `!python charts.py`
4. The charts appear in the file panel; right-click to download them.

**Option 2 — On your computer:**

    pip install matplotlib pandas
    python charts.py

## Data (FRED series)

| Series | Description |
|---|---|
| `WALCL` | Fed total assets (weekly, averaged to monthly) |
| `M2SL` | M2 money stock |
| `TOTRESNS` | Total reserves of depository institutions |
| `DPSACBM027SBOG` | Deposits, all commercial banks |
| `PCTR` | Personal current transfer receipts |
| `CPIAUCSL` | Consumer price index (all urban consumers) |
| `M2V` | Velocity of M2 |
| `PSAVERT` | Personal saving rate |

## Notes

- The 2008 and 2020 comparisons use windows of equal length from the start of each crisis (August 2008 and February 2020).
- October 2025 CPI was not published; the script interpolates it.
- This is not investment advice.
