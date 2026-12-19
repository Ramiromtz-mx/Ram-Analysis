import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY="#1f3a5f"; GREY="#7f8c8d"; LIGHT="#eef3f8"
plt.rcParams.update({"font.family":"DejaVu Sans"})

def make_table(fname, title, subtitle, cols, rows, bold_col, source, widths):
    fig = plt.figure(figsize=(10, 1.9+0.55*len(rows)), dpi=200)
    ax = fig.add_axes([0.03, 0.14, 0.94, 0.58])
    ax.axis("off")
    fig.text(0.03, 0.93, title, fontsize=14, fontweight="bold", va="top")
    fig.text(0.03, 0.80, subtitle, fontsize=10, color=GREY, va="top")
    t = ax.table(cellText=rows, colLabels=cols, colWidths=widths, cellLoc="center", loc="center", bbox=[0,0,1,1])
    t.auto_set_font_size(False); t.set_fontsize(11.5)
    for (r,c), cell in t.get_celld().items():
        cell.set_edgecolor("white"); cell.set_linewidth(2)
        if r==0:
            cell.set_facecolor(NAVY); cell.set_text_props(color="white", fontweight="bold")
        else:
            cell.set_facecolor(LIGHT if r%2 else "white")
            if c==bold_col: cell.set_text_props(fontweight="bold", color=NAVY)
            if c==0: cell.set_text_props(fontweight="bold", ha="center")
    fig.text(0.03, 0.03, source, fontsize=8.5, color=GREY)
    fig.savefig(fname, bbox_inches="tight", pad_inches=0.15); plt.close()

# ---------- Table 1: real policy rates ----------
make_table("table1_real_rates.png",
      "In real terms, Banxico is still tight",
      "Policy rate minus latest available inflation",
      ["", "Policy rate", "Inflation (latest)", "Approx. real rate"],
      [["Mexico","6.25%","3.88% (November)","2.37%"],
       ["US","4.125% (midpoint)","3.8% (October PCE)","0.33%"]],
      3, "Source: Banxico, INEGI, Federal Reserve, BEA. Data as of Dec 18, 2026. Chart: Ramiro Maldonado.",
      [0.16,0.28,0.32,0.24])

# ---------- Table 2: 2027 scenarios ----------
make_table("table2_scenarios_2027.png",
      "The peso's 2027 cushion depends on Banxico",
      "Spread vs. the Fed if it reaches ~4.6% by end-2027 (median of its projections)",
      ["Banxico scenario", "Rate", "Spread vs. the Fed"],
      [["One cut","6.00%","~140 bp"],
       ["Hold","6.25%","~165 bp"],
       ["One hike","6.50%","~190 bp"]],
      2, "Source: Federal Reserve (December 2026 dot plot), author's calculations. Chart: Ramiro Maldonado.",
      [0.40,0.22,0.38])
print("Done: 2 tables saved")
