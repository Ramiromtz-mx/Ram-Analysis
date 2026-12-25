"""
Same Printing Press, Different Outcome — Part 1 charts
Why the Fed's 2008 balance-sheet expansion did not cause inflation and the 2020 one did.

Data: FRED (Federal Reserve Bank of St. Louis). The script downloads each series
directly from FRED's public CSV endpoint (no API key needed). If a local copy exists
in ./data/<SERIES_ID>.csv, it is used instead (useful for offline runs).

Author: Ramiro Maldonado
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

NAVY = "#1f3a5f"; RED = "#c0392b"; GREY = "#7f8c8d"; LIGHT = "#d6e2ef"; GOLD = "#b9770e"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titleweight": "bold", "axes.titlesize": 14})
AUTHOR = "Chart: Ramiro Maldonado"


def load(series_id):
    """Load a FRED series from ./data if available, otherwise download it."""
    path = os.path.join("data", f"{series_id}.csv")
    src = path if os.path.exists(path) else f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}"
    df = pd.read_csv(src, parse_dates=[0], index_col=0)
    s = pd.to_numeric(df.iloc[:, 0], errors="coerce")
    return s


def monthly(s):
    """Convert any frequency to monthly averages (weekly series such as WALCL)."""
    return s.resample("MS").mean()


def footer(fig, text):
    fig.text(0.01, 0.01, text, fontsize=8.5, color=GREY, ha="left")


def headline(ax, title, subtitle):
    ax.set_title(title, loc="left", pad=24)
    ax.text(0, 1.02, subtitle, transform=ax.transAxes, fontsize=10, color=GREY)


# ---------------------------------------------------------------------------
fed = monthly(load("WALCL")) / 1e6          # millions -> trillions of USD
m2 = load("M2SL") / 1e3                     # billions -> trillions of USD
reserves = load("TOTRESNS") / 1e3           # billions -> trillions of USD
deposits = load("DPSACBM027SBOG") / 1e3     # billions -> trillions of USD
transfers = load("PCTR") / 1e3              # billions (annual rate) -> trillions
cpi = load("CPIAUCSL").interpolate()
velocity = load("M2V")
saving = load("PSAVERT")

# ---------- Chart 1: same tool, different result ----------
episodes = [("2008 crisis", "2008-08-01"), ("2020 pandemic", "2020-02-01")]
fig, axs = plt.subplots(1, 2, figsize=(11, 5.4), dpi=200, sharey=True)
for ax, (name, start) in zip(axs, episodes):
    idx = pd.date_range(start, periods=37, freq="MS")
    f = fed.reindex(idx); f = f / f.iloc[0] * 100
    m = m2.reindex(idx); m = m / m.iloc[0] * 100
    months = range(len(idx))
    ax.plot(months, f.values, color=NAVY, lw=2.6, label="Fed balance sheet")
    ax.plot(months, m.values, color=RED, lw=2.6, label="M2 (money held by the public)")
    ax.axhline(100, color=GREY, lw=0.8, ls=":")
    ax.text(36, f.iloc[-1] + 6, f"{f.iloc[-1]:.0f}", color=NAVY, ha="right", fontweight="bold")
    ax.text(36, m.iloc[-1] + 6, f"{m.iloc[-1]:.0f}", color=RED, ha="right", fontweight="bold")
    ax.set_title(f"{name} (start = 100)", fontsize=12, loc="left")
    ax.set_xlabel("Months after the start of the crisis")
    ax.set_xticks([0, 12, 24, 36])
axs[0].legend(frameon=False, loc="upper left")
fig.suptitle("Same tool, different result", x=0.01, ha="left", fontweight="bold", fontsize=14, y=0.99)
fig.text(0.01, 0.905, "In relative terms the Fed's balance sheet grew more after 2008 than after 2020, but money held by the public rose far less",
         fontsize=10, color=GREY)
fig.subplots_adjust(bottom=0.17, top=0.80, wspace=0.12)
footer(fig, f"Source: FRED (WALCL, M2SL). Index: Aug 2008 = 100 and Feb 2020 = 100. {AUTHOR}.")
fig.savefig("chart1_same_tool_different_result.png"); plt.close()

# ---------- Chart 2: where the new money ended up ----------
windows = {"2008 crisis\n(Aug 2008 – Jun 2010)": ("2008-08-01", "2010-06-01"),
           "2020 pandemic\n(Feb 2020 – Dec 2021)": ("2020-02-01", "2021-12-01")}
labels, d_res, d_dep = [], [], []
for lab, (a, b) in windows.items():
    labels.append(lab)
    d_res.append(reserves[b] - reserves[a])
    d_dep.append(deposits[b] - deposits[a])
fig, ax = plt.subplots(figsize=(10, 5.6), dpi=200)
x = range(len(labels)); w = 0.36
b1 = ax.bar([i - w / 2 for i in x], d_res, w, color=NAVY, label="Bank reserves at the Fed")
b2 = ax.bar([i + w / 2 for i in x], d_dep, w, color=RED, label="Bank deposits (households and firms)")
for bars in (b1, b2):
    for r in bars:
        ax.text(r.get_x() + r.get_width() / 2, r.get_height() + 0.07, f"+${r.get_height():.2f}T",
                ha="center", fontsize=12, fontweight="bold")
ax.set_xticks(list(x)); ax.set_xticklabels(labels)
ax.set_ylabel("Change, trillions of USD"); ax.set_ylim(0, 5.3)
ax.legend(frameon=False, loc="upper left")
headline(ax, "In 2008 the money stayed in banks. In 2020 it reached the public",
         "Change in bank reserves and bank deposits over the first 22 months of each crisis")
fig.subplots_adjust(bottom=0.16, top=0.86)
footer(fig, f"Source: FRED (TOTRESNS, DPSACBM027SBOG), monthly data. {AUTHOR}.")
fig.savefig("chart2_reserves_vs_deposits.png"); plt.close()

# ---------- Chart 3: the fiscal channel ----------
t = transfers["2007-01-01":"2023-12-01"]
fig, ax = plt.subplots(figsize=(10, 5.6), dpi=200)
ax.plot(t.index, t.values, color=NAVY, lw=2.2)
ax.fill_between(t.index, t.values, t.min() * 0.95, color=LIGHT)
notes = [("2008-05-01", "2008 tax rebates", "2006-12-01", 3.3),
         ("2009-05-01", "2009 stimulus (ARRA)", "2010-03-01", 3.3),
         ("2020-04-01", "CARES Act checks", "2017-10-01", 6.6),
         ("2021-01-01", "Dec 2020 package", "2017-10-01", 5.6),
         ("2021-03-01", "American Rescue Plan", "2021-09-01", 7.6)]
for d, txt, tx, ty in notes:
    d = pd.Timestamp(d)
    ax.annotate(txt, xy=(d, t[d]), xytext=(pd.Timestamp(tx), ty), ha="left", fontsize=9.5,
                arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
ax.set_ylim(t.min() * 0.95, 9.6); ax.set_ylabel("Trillions of USD, annual rate")
headline(ax, "The difference was the government's checks",
         "Personal current transfer receipts (Social Security, unemployment benefits, stimulus payments), 2007–2023")
fig.subplots_adjust(bottom=0.12, top=0.86)
footer(fig, f"Source: FRED (PCTR), BEA. Seasonally adjusted annual rate. {AUTHOR}.")
fig.savefig("chart3_fiscal_transfers.png"); plt.close()

# ---------- Chart 4: money growth led inflation ----------
m2_yoy = (m2.pct_change(12) * 100)["2017-01-01":]
cpi_yoy = (cpi.pct_change(12) * 100)["2017-01-01":]
fig, ax = plt.subplots(figsize=(10, 5.6), dpi=200)
ax.plot(m2_yoy.index, m2_yoy.values, color=RED, lw=2.4, label="M2 growth (year over year)")
ax.plot(cpi_yoy.index, cpi_yoy.values, color=NAVY, lw=2.4, label="CPI inflation (year over year)")
ax.axhline(0, color=GREY, lw=0.8)
pm, pc = m2_yoy.idxmax(), cpi_yoy.idxmax()
ax.annotate(f"M2 peak: {m2_yoy.max():.1f}%\n({pm:%b %Y})", xy=(pm, m2_yoy.max()), xytext=(pd.Timestamp("2017-06-01"), 22),
            fontsize=10, color=RED, arrowprops=dict(arrowstyle="->", color=RED))
ax.annotate(f"CPI peak: {cpi_yoy.max():.1f}%\n({pc:%b %Y})", xy=(pc, cpi_yoy.max()), xytext=(pd.Timestamp("2023-03-01"), 14),
            fontsize=10, color=NAVY, arrowprops=dict(arrowstyle="->", color=NAVY))
lag = (pc.year - pm.year) * 12 + (pc.month - pm.month)
ax.annotate("", xy=(pc, -2.5), xytext=(pm, -2.5), arrowprops=dict(arrowstyle="<->", color=GREY))
ax.text(pm + (pc - pm) / 2, -1.9, f"{lag} months", ha="center", fontsize=10, color="#333")
ax.set_ylabel("%"); ax.legend(frameon=False, loc="upper right")
headline(ax, f"Money growth peaked {lag} months before inflation did",
         "Annual growth of M2 and of the consumer price index, 2017–2026")
fig.subplots_adjust(bottom=0.12, top=0.86)
footer(fig, f"Source: FRED (M2SL, CPIAUCSL). Oct 2025 CPI interpolated (no release). {AUTHOR}.")
fig.savefig("chart4_money_growth_vs_inflation.png"); plt.close()

# ---------- Chart 5: money that could not be spent ----------
s = saving["2019-01-01":"2023-12-01"]
v = velocity["2019-01-01":"2023-12-01"]
fig, ax = plt.subplots(figsize=(10, 5.6), dpi=200)
ax.bar(s.index, s.values, width=25, color=LIGHT, edgecolor=NAVY, linewidth=0.4, label="Personal saving rate (left)")
ax.set_ylabel("Saving rate, % of disposable income")
ax2 = ax.twinx(); ax2.spines["right"].set_visible(True)
ax2.plot(v.index + pd.DateOffset(months=1), v.values, color=RED, lw=2.6, marker="o", ms=4, label="Velocity of M2 (right)")
ax2.set_ylabel("Velocity of M2 (GDP / M2)", color=RED); ax2.tick_params(axis="y", colors=RED)
ax.annotate(f"{s.max():.1f}% (Apr 2020)", xy=(s.idxmax(), s.max()), xytext=(pd.Timestamp("2020-10-01"), 30),
            fontsize=10, arrowprops=dict(arrowstyle="->", color=NAVY))
ax2.annotate(f"{v.min():.2f}: lowest\nsince 1959", xy=(v.idxmin() + pd.DateOffset(months=1), v.min()),
             xytext=(pd.Timestamp("2019-01-01"), 1.27), fontsize=10, color=RED, arrowprops=dict(arrowstyle="->", color=RED))
h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels()
ax.legend(h1 + h2, l1 + l2, frameon=False, loc="upper right")
headline(ax, "Money that couldn't be spent",
         "In 2020 households saved the new money and velocity collapsed; when the economy reopened, both reversed")
fig.subplots_adjust(bottom=0.12, top=0.86, right=0.88)
footer(fig, f"Source: FRED (PSAVERT, M2V). Velocity is quarterly. {AUTHOR}.")
fig.savefig("chart5_saving_and_velocity.png"); plt.close()

print("Done: 5 charts saved")
