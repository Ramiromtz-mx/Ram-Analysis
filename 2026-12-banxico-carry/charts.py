import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

NAVY="#1f3a5f"; RED="#c0392b"; GREY="#7f8c8d"; GREEN="#2e7d32"; LIGHT="#d6e2ef"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"axes.spines.top":False,
                     "axes.spines.right":False,"axes.titleweight":"bold","axes.titlesize":14})
SOURCE="Source: Banxico, Federal Reserve. Data as of Dec 18, 2026. Chart: Ramiro Maldonado."

def footer(fig, txt=SOURCE):
    fig.text(0.01, 0.01, txt, fontsize=8.5, color=GREY, ha="left")

# ---------- Chart 1: policy rates and spread ----------
d = pd.date_range("2026-07-01","2026-12-31",freq="D")
bx = pd.Series(6.50, index=d); bx[bx.index>="2026-11-06"]=6.25
fu = pd.Series(3.75, index=d); fu[fu.index>="2026-09-17"]=4.00; fu[fu.index>="2026-12-10"]=4.25
fl = fu-0.25
fig, ax = plt.subplots(figsize=(10,5.6), dpi=200)
ax.fill_between(d, fu, bx, color=LIGHT, step="post", label="Spread")
ax.step(d, bx, where="post", color=NAVY, lw=2.6, label="Banxico")
ax.fill_between(d, fl, fu, color=RED, alpha=.35, step="post")
ax.step(d, fu, where="post", color=RED, lw=2.2, label="Fed (target range)")
for x,txt,y in [("2026-09-16","Fed +25 bp\nSep 16",3.3),("2026-11-05","Banxico −25 bp\nNov 5",5.7),("2026-12-09","Fed +25 bp\nDec 9",3.3)]:
    ax.axvline(pd.Timestamp(x), color=GREY, ls=":", lw=1)
    ax.text(pd.Timestamp(x), y, txt, fontsize=9, color="#333", ha="center")
for x,v in [("2026-08-10","275 bp"),("2026-10-12","250 bp"),("2026-11-22","225 bp"),("2026-12-21","200 bp")]:
    ax.text(pd.Timestamp(x), 5.15, v, ha="center", fontsize=10, color=NAVY, fontweight="bold")
ax.set_ylim(3.0,7.4); ax.set_ylabel("%")
ax.set_xticks(pd.to_datetime(["2026-07-01","2026-08-01","2026-09-01","2026-10-01","2026-11-01","2026-12-01","2027-01-01"]))
ax.set_xticklabels(["Jul","Aug","Sep","Oct","Nov","Dec","Jan"])
ax.set_title("The peso's cushion shrank by 75 bp in three months", loc="left", pad=22)
ax.text(0,1.02,"Banxico policy rate vs. Fed target range, 2H 2026 (spread over the upper bound)",transform=ax.transAxes,fontsize=10,color=GREY)
ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(0,1.0), ncol=3)
fig.subplots_adjust(bottom=0.12, top=0.86); footer(fig)
fig.savefig("chart1_rates_spread.png"); plt.close()

# ---------- Chart 2: two panels, Q4 2026 ----------
adv = [("Fed (US)",25),("ECB (euro area)",25),("Bank of England",25),("Bank of Japan",25)]
lat = [("Colombia",25),("Chile",25),("Brazil",0),("Banxico (Mexico)",-25)]
fig, axs = plt.subplots(1,2, figsize=(11,5.4), dpi=200, sharex=True)
for ax,(data,ttl) in zip(axs,[(adv,"Advanced-economy central banks"),(lat,"Latin America")]):
    names=[x[0] for x in data]; moves=[x[1] for x in data]
    y=list(range(len(names)))[::-1]
    col=[GREEN if v>0 else (RED if v<0 else GREY) for v in moves]
    ax.barh(y, [v if v!=0 else 0.0001 for v in moves], color=col, height=.6)
    ax.axvline(0,color="#333",lw=1)
    for yi,v in zip(y,moves):
        txt = f"{v:+d} bp" if v!=0 else "hold"
        ax.text(v+(2 if v>=0 else -2), yi, txt, va="center", ha="left" if v>=0 else "right", fontsize=11, fontweight="bold",
                color="#333" if v!=0 else GREY)
    ax.set_yticks(y); ax.set_yticklabels(names); ax.set_xlim(-45,45)
    ax.spines["left"].set_visible(False); ax.tick_params(axis="y",length=0)
    ax.set_title(ttl, fontsize=12, loc="left")
    ax.set_xticks([-25,0,25])
fig.suptitle("In the last quarter, Banxico was the only one to cut", x=0.01, ha="left", fontweight="bold", fontsize=14, y=0.98)
fig.text(0.01,0.905,"Change in policy rate, Oct 1 to Dec 18, 2026 (bp). Brazil last cut in September and has held since.",fontsize=10,color=GREY)
fig.subplots_adjust(bottom=0.12, top=0.80, left=0.19, wspace=0.6)
footer(fig,"Source: Fed, ECB, Bank of England, Bank of Japan, Banco de la República, Banco Central de Chile, Banco Central do Brasil, Banxico. Chart: Ramiro Maldonado.")
fig.savefig("chart2_policy_stance.png"); plt.close()

# ---------- Chart 3: carry vs. depreciation ----------
labels = ["Carry earned\nin 6 weeks","Carry over\na full year","Peso depreciation\nsince the cut"]
vals = [2.0*43/365, 2.0, (20.0927/18.7147-1)*100]
fig, ax = plt.subplots(figsize=(10,5.4), dpi=200)
b = ax.bar(labels, vals, color=[LIGHT, NAVY, RED], width=.55)
for r,v in zip(b,vals):
    ax.text(r.get_x()+r.get_width()/2, v+0.12, f"{v:.1f}%" if v>1 else f"{v:.2f}%", ha="center", fontsize=13, fontweight="bold")
ax.set_ylim(0,8.6); ax.spines["left"].set_visible(False); ax.set_yticks([])
ax.set_title("In six weeks, the peso lost more than three and a half years of carry", loc="left", pad=22)
ax.text(0,1.02,"Carry approximated by the policy-rate spread (200 bp) vs. change in the USD/MXN FIX (Nov 5 to Dec 18)",transform=ax.transAxes,fontsize=10,color=GREY)
fig.subplots_adjust(bottom=0.17, top=0.86)
footer(fig,"Source: Banxico (FIX Nov 5: 18.7147; FIX Dec 18: 20.0927), Federal Reserve. Illustrative approximation, excludes transaction costs. Chart: Ramiro Maldonado.")
fig.savefig("chart3_carry_vs_depreciation.png"); plt.close()
print("Done: 3 charts saved", [round(v,2) for v in vals])
