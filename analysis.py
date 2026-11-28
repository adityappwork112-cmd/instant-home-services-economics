"""Instant home services: what do the published numbers imply about unit economics?
Every INPUT below is either (S#) a row id in data/sourced_metrics.csv or (A) an
assumption I chose. Outputs are my calculations, not reported facts."""
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt

# ---- Inputs from sourced data (ids refer to data/sourced_metrics.csv)
AOV = {"Urban Company overall (Dec-25 qtr)": 172, "UC InstaHelp (Q2 FY27)": 114, "Snabbit (NTV/job, Q2 FY27)": 113, "Snabbit (NOV, Q1 FY27 claim)": 130}  # S9; InstaHelp NOV; 73 cr / 6.45M jobs; S: ">130"
PARTNER_MONTHLY = {"Urban Company": 26400, "Snabbit": 27500}  # S7; S15 midpoint of 25,000-30,000
TAKE_LOW, TAKE_HIGH = 0.30, 0.33                               # S8 (Urban Company marketplace; used as a proxy for others: ASSUMPTION A1)
BREAKEVEN_JOBS_PER_DAY = 500                                   # S19
SNABBIT_DAILY_JOBS = 40_000; ARR_USD_M = (35, 40)              # S16, S17
INR_PER_USD = 527e7 / 56e6                                     # S18, implied by the crore/USD pair in one article
WORK_DAYS = 26                                                 # A2: working days per month

# ---- 1. Jobs per partner per day needed to hit stated monthly earnings
rows = []
for who, aov in AOV.items():
    earn = PARTNER_MONTHLY["Urban Company"] if who.startswith(("Urban","UC")) else PARTNER_MONTHLY["Snabbit"]
    for take in (TAKE_LOW, TAKE_HIGH):
        payout = aov * (1 - take)
        rows.append(dict(platform=who, aov=aov, take=take, payout_per_job=round(payout,1),
                         jobs_per_month=round(earn/payout), jobs_per_day=round(earn/payout/WORK_DAYS,1)))
t1 = pd.DataFrame(rows); t1.to_csv("data/out_jobs_needed_per_partner.csv", index=False); print(t1.to_string(index=False))

# ---- 2. Partners needed in a micro-market at the claimed 500 jobs/day breakeven
t1["partners_for_500_jobs_day"] = (BREAKEVEN_JOBS_PER_DAY / t1["jobs_per_day"]).round()
t1.to_csv("data/out_jobs_needed_per_partner.csv", index=False)

# ---- 3. Contribution per order heatmap (AOV x variable cost). Variable cost is an ASSUMPTION (A3): payment fees, support, discounts, insurance. Not disclosed by any company.
aovs = np.arange(100, 281, 20); costs = np.arange(10, 71, 10); take = 0.31  # midpoint of S8
grid = np.array([[a*take - c for a in aovs] for c in costs])
fig, ax = plt.subplots(figsize=(8,4.5)); im = ax.imshow(grid, cmap="RdYlGn", aspect="auto", origin="lower")
ax.set_xticks(range(len(aovs)), aovs); ax.set_yticks(range(len(costs)), costs)
ax.set_xlabel("Average order value (INR)"); ax.set_ylabel("Variable cost per order, ASSUMED (INR)")
for i in range(len(costs)):
    for j in range(len(aovs)): ax.text(j,i,f"{grid[i,j]:.0f}",ha="center",va="center",fontsize=8)
ax.set_title("Contribution per order (INR) at 31% take rate (midpoint of 30-33%)"); fig.colorbar(im); fig.tight_layout(); fig.savefig("charts/contribution_heatmap.png", dpi=150)

# ---- 4. Three different "size" measures for Snabbit (they are NOT interchangeable)
print("Snabbit FY26 filed revenue: INR 12.25 cr (S31)")
print("Snabbit Q2 FY27 company-reported NTV alone: INR 73 cr; annualised x4 = INR 292 cr (my arithmetic, different measure)")
print(f"Run-rate claim USD 35-40M at INR {INR_PER_USD:.0f}/USD = INR {35*INR_PER_USD/10:.0f}-{40*INR_PER_USD/10:.0f} cr (S17)")
for aov in (113,130):
    print(f"40,000 jobs/day (end FY26) x 365 x INR {aov} = INR {SNABBIT_DAILY_JOBS*365*aov/1e7:.0f} cr = USD {SNABBIT_DAILY_JOBS*365*aov/INR_PER_USD/1e6:.0f}M")

# ---- 5. Monthly orders, July 2026 (Entrackr citing a Moneycontrol report; definitions of "order" and "job" differ by company)
orders = {"UC InstaHelp":1.9,"Snabbit":1.85,"Pronto":1.25}
fig, ax = plt.subplots(figsize=(6,3.5)); b=ax.bar(orders.keys(), list(orders.values()), color=["#e67e22","#c0392b","#7f8c8d"]); ax.bar_label(b)
ax.set_ylabel("Million per month (July 2026)"); ax.set_title("Quick home services volume, as reported (definitions differ)", fontsize=10); fig.tight_layout(); fig.savefig("charts/monthly_orders.png", dpi=150)
