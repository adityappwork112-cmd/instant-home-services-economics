"""Benchmarks: Zomato, Swiggy (food delivery / quick commerce) vs Urban Company and Snabbit.
All inputs are in data/benchmarks_zomato_swiggy_uc_snabbit.csv (with URLs). Calculations here are mine."""
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, numpy as np, pandas as pd
ts = pd.read_csv("data/timeseries_benchmarks.csv")   # sourced series, one URL per row
def ser(co, metric, yrs): 
    d = ts[(ts.company.str.startswith(co)) & (ts.metric == metric)].set_index("fiscal_year").value
    return [d.get(y, np.nan) for y in yrs]
def note(fig, text): fig.text(0.01, 0.005, text, fontsize=6.5, color="#555", ha="left", va="bottom")
# 1. Net profit/loss path (INR crore): Zomato FY22-26, Swiggy FY22-25 (Swiggy FY26 not used: not read)
yrs=["FY22","FY23","FY24","FY25","FY26"]
z=ser("Zomato","Consolidated PAT",yrs); s=ser("Swiggy","Consolidated net loss",yrs)
x=np.arange(5); fig,ax=plt.subplots(figsize=(7.5,4.2))
ax.bar(x-.2,z,.4,label="Zomato / Eternal",color="#c0392b"); ax.bar(x+.2,s,.4,label="Swiggy",color="#e67e22")
ax.axhline(0,color="grey",lw=.8); ax.set_xticks(x,yrs); ax.set_ylabel("Net profit (INR crore)"); ax.legend()
ax.set_title("Food delivery leaders: years of losses before profit\n(Swiggy FY26 not included)",fontsize=10); fig.tight_layout(rect=(0,.04,1,1)); note(fig,"Source: Eternal company overview Apr 2026; Swiggy IPO note and results coverage (data/timeseries_benchmarks.csv). Swiggy FY22-23 from a broker note."); fig.savefig("charts/zomato_swiggy_net_profit.png",dpi=150)
# 2. Zomato food delivery adj EBITDA % of NOV vs Snabbit Q2 FY27 EBITDA % of NTV
fig,ax=plt.subplots(figsize=(7.5,4.2))
lab=yrs+["Snabbit\nQ2 FY27","UC InstaHelp\nQ2 FY27"]
snab=-199; ih=-174/71*100
vals=ser("Zomato","Food delivery adj EBITDA % of NOV",yrs)
ax.bar(range(5),vals,color="#2c3e50"); ax.bar([5],[snab],color="#c0392b"); ax.bar([6],[ih],color="#e67e22")
for i,v in enumerate(vals+[snab,ih]): ax.text(i,v+(6 if v>=0 else -22),f"{v:.1f}%",ha="center",fontsize=8)
ax.set_xticks(range(7),lab,fontsize=8); ax.axhline(0,color="grey",lw=.8); ax.set_ylim(-300,40)
ax.set_ylabel("Adj. EBITDA, % of net order value (NOV/NTV)"); ax.set_title("Zomato food delivery margin path vs today's instant home services",fontsize=10)
fig.tight_layout(rect=(0,.05,1,1)); note(fig,"Source: Eternal overview Apr 2026; Snabbit and UC Q2 FY27 company reports. Definitions differ (NOV vs NTV, adjusted vs reported)."); fig.savefig("charts/margin_path_vs_zomato.png",dpi=150)
# 3. Years from launch to first positive adjusted EBITDA (fiscal year end)
fig,ax=plt.subplots(figsize=(7.5,3.8))
items=[("Zomato food delivery\n(launched 2015, positive FY24)",9.0,True),("Urban Company\n(founded 2014, positive FY25)",10.4,True),("Blinkit under Zomato\n(from Aug 2022, break-even Q3 FY26)",3.4,True),("Snabbit\n(founded 2024, not positive yet)",2.6,False)]
for i,(n,v,done) in enumerate(items): ax.barh(i,v,color="#2c3e50" if done else "#c0392b",hatch=None if done else "//")
ax.set_yticks(range(4),[i[0] for i in items],fontsize=8); ax.invert_yaxis(); ax.set_xlabel("Years")
for i,(n,v,d) in enumerate(items): ax.text(v+.1,i,f"{v:.1f}"+("" if d else " and counting"),va="center",fontsize=8)
ax.set_title("Time to first positive adjusted EBITDA (approximate, my arithmetic)",fontsize=10); fig.tight_layout(rect=(0,.05,1,1)); note(fig,"Years counted from launch/founding year to the fiscal year end of first positive adj. EBITDA; approximate. See data/benchmarks CSV."); fig.savefig("charts/years_to_profit.png",dpi=150)
print("Zomato FD NOV CAGR FY22-26: %.1f%%" % (((ser("Zomato","Food delivery NOV",["FY26"])[0]/ser("Zomato","Food delivery NOV",["FY22"])[0])**(1/4)-1)*100))
print("UC FY25 PAT 239.8 minus tax credit 211.2 = %.1f (PBT 28.6)" % (239.8-211.2))
print("Snabbit Q2 FY27 EBITDA loss / NTV = %.0f%%; UC InstaHelp = %.0f%%" % (145/73*100, 174/71*100))
print("Snabbit FY26: expenses 194.76 / revenue 12.25 = %.1fx (article says 15.92 per rupee incl. other items)" % (194.76/12.25))
print("Snabbit Q2 FY27 NTV 73 cr vs FY26 revenue 12.25 cr: %.1fx (different measures and periods)" % (73/12.25))
print("Snabbit total raised USD112M at implied INR/USD 94.1 = INR %.0f cr; Series D INR 527 cr" % (112e6*94.1/1e7))
