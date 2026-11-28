"""Scenario model for instant home services. THESE ARE PROJECTIONS, NOT FACTS.
Starting points are reported figures (S = row in data/sourced_metrics.csv). Every other number is
an ASSUMPTION in the SCENARIOS blocks below: change them and rerun. Outputs go to data/out_*.csv and charts/.

Mechanics (quarterly):
  jobs_t      = jobs_(t-1) * (1 + job_growth * decay^t)   # growth fades each quarter
  nov_t       = nov_(t-1) * (1 + nov_growth)            # price/order value per job, after discounts
  var_loss_t  = max(var_loss_(t-1) - d, -cap * nov_t)    # d = INR per job the variable loss shrinks each quarter (density, utilisation)
  fixed_t     = fixed_(t-1) * (1 + fixed_growth)
  EBITDA_t    = -(jobs_t * (var_loss_t - (nov_t - nov_0))) - fixed_t   # extra order value drops straight to margin
"""
import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt

QUARTERS = ["Q2 FY27","Q3 FY27","Q4 FY27","Q1 FY28","Q2 FY28","Q3 FY28","Q4 FY28","Q1 FY29","Q2 FY29","Q3 FY29","Q4 FY29","Q1 FY30","Q2 FY30"]
N = len(QUARTERS)-1   # 12 quarters ahead
DECAY = 0.85          # ASSUMPTION A0: job growth rate shrinks 15% each quarter (no market grows at a constant 20-30% a quarter forever)

def run(start, sc):
    jobs, nov, fixed = start["jobs"], start["nov"], start["fixed_cr"]
    var = start["var_loss"]; nov0 = nov
    out = []
    for t in range(N+1):
        if t > 0:
            jobs *= 1+sc["job_growth"]*DECAY**t; nov *= 1+sc["nov_growth"]; fixed *= 1+sc["fixed_growth"]
            var = max(var - sc["d"], -sc["cap"]*nov)
        ebitda_cr = -(jobs*(var-(nov-nov0)))/1e7 - fixed
        out.append(dict(quarter=QUARTERS[t], jobs_m=jobs/1e6, nov=nov, var_loss_per_job=var-(nov-nov0), ebitda_cr=ebitda_cr))
    return pd.DataFrame(out)

# ============ A. SNABBIT (unlisted). Start = Q2 FY27 company-reported KPIs (S: jobs 6.45M, NTV 73 cr, EBITDA loss 145 cr)
J0, NTV0, LOSS0 = 6.45e6, 73e7, 145e7
nov0 = NTV0/J0                     # about INR 113 per job
loss_per_job0 = LOSS0/J0           # about INR 225 per job
FIXED_SHARE = 0.30                 # ASSUMPTION A1: 30% of today's loss is fixed cost (sensitivity table below)
snab_start = dict(jobs=J0, nov=nov0, var_loss=loss_per_job0*(1-FIXED_SHARE), fixed_cr=loss_per_job0*FIXED_SHARE*J0/1e7)
# Reconciliation: quarter 0 must reproduce the reported EBITDA loss exactly, whatever the fixed-cost split.
_t0 = run(snab_start, dict(job_growth=0, nov_growth=0, d=0, fixed_growth=0, cap=1)).ebitda_cr.iloc[0]
assert abs(_t0 + 145) < 0.5, f"model does not reconcile to reported Snabbit loss: {_t0}"
SNAB = {   # ASSUMPTIONS A2-A6 (quarterly)
 "Bear": dict(job_growth=0.08, nov_growth=-0.03, d=8,  fixed_growth=0.08, cap=0.15),
 "Base": dict(job_growth=0.18, nov_growth=0.02,  d=18, fixed_growth=0.06, cap=0.15),
 "Bull": dict(job_growth=0.30, nov_growth=0.04,  d=30, fixed_growth=0.05, cap=0.15),
}
def breakeven(df):
    hit = df[df.ebitda_cr >= 0]
    return None if hit.empty else hit.iloc[0].quarter
rows=[]; sn={}
for k,sc in SNAB.items():
    df = run(snab_start, sc); sn[k]=df
    burn = -df.ebitda_cr.clip(upper=0).iloc[1:].sum()
    be = breakeven(df)
    rows.append(dict(company="Snabbit", scenario=k, breakeven_quarter=be or "not within 12 quarters", cumulative_burn_cr=round(burn),
                     peak_quarterly_loss_cr=round(-df.ebitda_cr.min()), jobs_per_day_end_k=round(df.jobs_m.iloc[-1]*1e6/91/1e3), **{f"assump_{a}":b for a,b in sc.items()}))
    df.round(2).to_csv(f"data/out_snabbit_{k.lower()}.csv", index=False)

# ============ B. URBAN COMPANY (listed): InstaHelp + core. Start = Q2 FY27 (S: orders 6.2M, loss 174 cr, NTV 71 cr, core adj EBITDA +30 cr)
uc_o0, uc_loss0, uc_ntv0 = 6.2e6, 174e7, 71e7
uc_nov0 = 114; uc_loss_per_order0 = uc_loss0/uc_o0       # about INR 281 (company says 279)
UC = {     # ASSUMPTIONS B1-B5 (quarterly)
 "Bear": dict(job_growth=0.10, nov_growth=-0.03, d=15, core_growth=0.05),
 "Base": dict(job_growth=0.22, nov_growth=0.01,  d=35, core_growth=0.12),
 "Bull": dict(job_growth=0.35, nov_growth=0.03,  d=55, core_growth=0.20),
}
UC_FIXED_SHARE = 0.20              # ASSUMPTION B6
uc = {}
for k,sc in UC.items():
    start = dict(jobs=uc_o0, nov=uc_nov0, var_loss=uc_loss_per_order0*(1-UC_FIXED_SHARE), fixed_cr=uc_loss_per_order0*UC_FIXED_SHARE*uc_o0/1e7)
    ih = run(start, dict(job_growth=sc["job_growth"], nov_growth=sc["nov_growth"], d=sc["d"], fixed_growth=0.04, cap=0.10))
    core = 30*(1+sc["core_growth"])**np.arange(N+1)
    cons = ih.copy(); cons["core_cr"]=core; cons["consolidated_cr"]=ih.ebitda_cr+core; uc[k]=cons
    be = cons[cons.consolidated_cr>=0]
    burn = -cons.consolidated_cr.clip(upper=0).iloc[1:].sum()
    rows.append(dict(company="Urban Company (consolidated)", scenario=k, breakeven_quarter=(be.iloc[0].quarter if not be.empty else "not within 12 quarters"),
        cumulative_burn_cr=round(burn), peak_quarterly_loss_cr=round(-cons.consolidated_cr.min()), jobs_per_day_end_k=round(cons.jobs_m.iloc[-1]*1e6/91/1e3),
        **{f"assump_{a}":b for a,b in sc.items()}))
    cons.round(2).to_csv(f"data/out_uc_{k.lower()}.csv", index=False)
res = pd.DataFrame(rows); res.to_csv("data/out_scenario_summary.csv", index=False)
print(res[["company","scenario","breakeven_quarter","cumulative_burn_cr","peak_quarterly_loss_cr","jobs_per_day_end_k"]].to_string(index=False))

# ============ C. Sensitivity: Snabbit Base, vary assumed fixed share (A1) and variable-loss improvement d (A4)
sens=[]
for fs in (0.15,0.30,0.45):
    for d in (10,18,30):
        st=dict(snab_start); st["var_loss"]=loss_per_job0*(1-fs); st["fixed_cr"]=loss_per_job0*fs*J0/1e7
        sc=dict(SNAB["Base"]); sc["d"]=d
        df=run(st,sc); sens.append(dict(fixed_share=fs, d_inr_per_qtr=d, breakeven=breakeven(df) or ">12q", cum_burn_cr=round(-df.ebitda_cr.clip(upper=0).iloc[1:].sum())))
pd.DataFrame(sens).to_csv("data/out_snabbit_sensitivity.csv", index=False); print(pd.DataFrame(sens).to_string(index=False))

# ============ D. Utilisation check (descriptive, not a projection)
experts=25000; qdays=91
obs_avg = J0/qdays/experts; obs_peak = 115000/experts
need = lambda nov,earn,payout_share: earn/(nov*payout_share)/26
print(f"Observed jobs per expert per day: Q2 FY27 average {obs_avg:.1f}, peak day {obs_peak:.1f} (experts '>25,000', assumed 25,000)")
print(f"Needed per expert per day for INR 27,500/month at NOV {nov0:.0f} and 69% payout share: {need(nov0,27500,0.69):.1f}")

# ============ charts
col={"Bear":"#c0392b","Base":"#2c3e50","Bull":"#27ae60"}
fig,ax=plt.subplots(figsize=(8,4.6))
for k,df in sn.items(): ax.plot(df.quarter, df.var_loss_per_job, marker="o", ms=3, color=col[k], label=k)
ax.axhline(0,color="grey",lw=.8); ax.set_ylabel("Variable loss per job (INR, +ve = loss)"); ax.tick_params(axis="x",rotation=60,labelsize=8)
ax.set_title("PROJECTION: Snabbit variable loss per job by scenario\n(assumption-driven, not a forecast of record)",fontsize=10); ax.legend(); fig.tight_layout(rect=(0,.05,1,1)); fig.text(0.01,0.005,"Projection. Start: Snabbit Q2 FY27 KPIs (company-reported, unaudited). Assumptions in model.py.",fontsize=6.5,color="#555"); fig.savefig("charts/proj_snabbit_loss_per_job.png",dpi=150)
fig,ax=plt.subplots(figsize=(8,4.6))
for k,df in sn.items(): ax.plot(df.quarter, df.ebitda_cr, marker="o", ms=3, color=col[k], label=k)
ax.axhline(0,color="grey",lw=.8); ax.set_ylabel("Quarterly EBITDA (INR crore)"); ax.tick_params(axis="x",rotation=60,labelsize=8)
ax.set_title("PROJECTION: Snabbit quarterly EBITDA (starts at reported -145 cr)",fontsize=10); ax.legend(); fig.tight_layout(rect=(0,.05,1,1)); fig.text(0.01,0.005,"Projection. Start: Snabbit Q2 FY27 KPIs (company-reported, unaudited). Assumptions in model.py.",fontsize=6.5,color="#555"); fig.savefig("charts/proj_snabbit_ebitda.png",dpi=150)
fig,ax=plt.subplots(figsize=(8,4.6))
for k,df in uc.items(): ax.plot(df.quarter, df.consolidated_cr, marker="o", ms=3, color=col[k], label=k)
ax.axhline(0,color="grey",lw=.8); gi=QUARTERS.index("Q3 FY28"); ax.axvline(gi,color="#e67e22",ls="--"); ax.text(gi+.15, ax.get_ylim()[1]*0.75, "company target:\nbreakeven by Q3 FY28",fontsize=8,color="#e67e22")
ax.set_ylabel("Consolidated adj. EBITDA (INR crore/qtr)"); ax.tick_params(axis="x",rotation=60,labelsize=8)
ax.set_title("PROJECTION: Urban Company consolidated adj. EBITDA vs its own guidance",fontsize=10); ax.legend(); fig.tight_layout(rect=(0,.05,1,1)); fig.text(0.01,0.005,"Projection. Start: UC Q2 FY27 shareholder letter. Target line: company guidance. Assumptions in model.py.",fontsize=6.5,color="#555"); fig.savefig("charts/proj_uc_consolidated.png",dpi=150)
fig,ax=plt.subplots(figsize=(6.5,3.8))
labs=["Observed avg\n(Q2 FY27)","Observed peak day\n(Aug 2026)","Needed for INR 27.5k/mo\nat NOV INR 113"]; vals=[obs_avg,obs_peak,need(nov0,27500,0.69)]
b=ax.bar(labs,vals,color=["#7f8c8d","#7f8c8d","#c0392b"]); ax.bar_label(b,fmt="%.1f"); ax.set_ylabel("Jobs per expert per day")
ax.set_title("Utilisation gap (assumes 25,000 experts; rough)",fontsize=10); fig.tight_layout(); fig.savefig("charts/utilisation_gap.png",dpi=150)

# ============ E. Tornado: one-at-a-time change to each Snabbit BASE assumption, effect on 12-quarter cumulative burn (INR crore)
base_burn = -run(snab_start, SNAB["Base"]).ebitda_cr.clip(upper=0).iloc[1:].sum()
torn=[]
for key,(lo,hi) in {"job_growth":(0.10,0.30),"nov_growth":(-0.02,0.06),"d":(8,30),"fixed_growth":(0.02,0.10)}.items():
    r=[]
    for v in (lo,hi):
        sc=dict(SNAB["Base"]); sc[key]=v; r.append(-run(snab_start,sc).ebitda_cr.clip(upper=0).iloc[1:].sum())
    torn.append((key,lo,hi,r[0],r[1]))
for fs in (0.15,0.45):
    st=dict(snab_start); st["var_loss"]=loss_per_job0*(1-fs); st["fixed_cr"]=loss_per_job0*fs*J0/1e7
    v=-run(st,SNAB["Base"]).ebitda_cr.clip(upper=0).iloc[1:].sum(); torn.append((f"fixed share {fs:.2f}",fs,fs,v,v))
tdf=pd.DataFrame(torn,columns=["assumption","low","high","burn_at_low","burn_at_high"]); tdf["base_burn"]=round(base_burn); tdf.round(3).to_csv("data/out_snabbit_tornado.csv",index=False)
labels={"job_growth":"Job growth per quarter (10% to 30%)","nov_growth":"Order value per job, per quarter (-2% to +6%)","d":"Loss per job falls by INR/qtr (8 to 30)","fixed_growth":"Fixed-cost growth per quarter (2% to 10%)"}
fig,ax=plt.subplots(figsize=(8,3.8)); rows_=[r for r in torn if r[0] in labels]
for i,(k,lo,hi,a,b) in enumerate(rows_):
    ax.barh(i,abs(b-a),left=min(a,b),color="#2c3e50"); ax.text(max(a,b)+15,i,f"{min(a,b):.0f} to {max(a,b):.0f}",va="center",fontsize=8)
ax.set_xlim(500,2200); ax.axvline(base_burn,color="#c0392b",ls="--"); ax.text(base_burn+8,len(rows_)-.45,f"base {base_burn:.0f}",color="#c0392b",fontsize=8)
ax.set_yticks(range(len(rows_)),[labels[r[0]] for r in rows_],fontsize=8); ax.invert_yaxis(); ax.set_xlabel("Cumulative 12-quarter EBITDA burn, INR crore (PROJECTION)")
ax.set_title("What moves Snabbit's projected burn most (one assumption at a time)",fontsize=10); fig.tight_layout(rect=(0,.05,1,1))
fig.text(0.01,0.005,"Projection from model.py. Starts at reported Q2 FY27; every range above is an assumption, not data.",fontsize=6.5,color="#555"); fig.savefig("charts/tornado_snabbit_burn.png",dpi=150)
print(tdf.round(0).to_string(index=False))

# ============ F. Funding coverage (facts vs projection). Series D INR 527 cr (S18). UC cash 1,901 cr (company-reported, Q2 FY27).
cov=[]
for k in ("Bear","Base","Bull"):
    b=-sn[k].ebitda_cr.clip(upper=0).iloc[1:].sum(); cov.append(dict(scenario=k,snabbit_burn_cr=round(b),series_d_cr=527,burn_over_series_d=round(b/527,2)))
pd.DataFrame(cov).to_csv("data/out_funding_coverage.csv",index=False); print(pd.DataFrame(cov).to_string(index=False))
