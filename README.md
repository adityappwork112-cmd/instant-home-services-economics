# Instant home services in India: unit economics, scenarios, and lessons from Zomato and Swiggy

Secondary research on Urban Company (listed), Snabbit (unlisted) and Pronto, using public sources only.
**Status: published 28 Nov 2026. Next review Feb 2027.** Facts and projections are kept apart:
- `data/*.csv` hold sourced facts. Every row has a source URL and a claim type (statutory filing, company-reported, founder-claim, press, broker note).
- `model.py` holds **projections**. They are my assumptions run through simple arithmetic. They are not forecasts of record.
- Figures are as read on 28 Nov 2026. Each row's `accessed` date and source URL let you check them. A few sources (Reuters, TechCrunch, a Taylor and Francis paper) block automated checks, so open those in a browser.

## Summary (read this first)
**Scope:** public-source analysis of three Indian instant home service players, as of 28 Nov 2026. Audience: someone deciding how much weight to put on reported numbers and on the growth story.
**Headline findings** (details and sources below):
1. Both Snabbit and Urban Company's InstaHelp lose roughly twice their net transaction value per quarter (199% and about 245%, Q2 FY27, definitions differ). Zomato's food delivery never ran worse than -4.2% of order value in FY22-FY26.
2. In my scenario model, Urban Company reaches consolidated breakeven in Q4 FY28 (base), one quarter after its own Q3 FY28 guidance. Snabbit's base-case 12-quarter burn (₹1,010 crore) is 1.9x its last funding round (₹527 crore).
3. The model says **volume growth alone barely changes the burn** (₹1,015-1,073 crore across 10-30% quarterly job growth). Order value per job (₹711-1,503 crore) and how fast loss per job falls (₹624-1,936 crore) matter most. These are the numbers to watch, and no company discloses them in full.
4. Zomato took about nine years from launch to say category-creation investment was "largely behind us". Instant home services start far deeper in the red, so the comparison is a caution, not a template.
5. Evidence quality is uneven: of 60 rows in `data/sourced_metrics.csv`, 10 are grade A (filed or audited), 19 grade B (company-reported), 12 grade C (press, broker, vendor), 19 grade D (founder or company claims). Snabbit's operating numbers sit mostly in D.
**What this does not answer:** true unit economics (no company discloses contribution margin or expert utilisation), Pronto's financials, or whether any projection will happen.

## How to read the evidence grades
A = statutory filing, audited accounts, government or peer-reviewed source. B = company-reported figures (results, shareholder letters, investor decks). C = third-party reporting or estimates (press, broker notes, research vendors). D = founder or company claims that are unaudited or not independently confirmed.
Grades are my classification, stored in the `evidence_grade` column so they can be challenged and changed. Each row also has `accessed` (the date I read the source).

## Glossary
NTV / NOV / GOV: net transaction value / net order value / gross order value, each company's own definition of money flowing through the platform (not revenue). Adjusted EBITDA: the company's own definition, which can exclude items such as share-based pay.
Take rate: share of an order the platform keeps. Variable loss per job: loss that scales with each job (expert pay above order value, discounts, support). Fixed cost: cost that does not scale with jobs (tech, corporate). Burn: sum of quarterly negative EBITDA, not cash flow. Series D: Snabbit's April 2026 funding round.

## Questions
1. What do reported numbers imply about how an instant home service order makes or loses money?
2. What can happen next (bear, base, bull), and what would have to be true for each?
3. How does this market's creation compare with Zomato and Swiggy's?
4. How does a listed company (Urban Company) differ from an unlisted one (Snabbit) in what can be seen?

## Correction to an earlier draft
An earlier version of this repo suggested Snabbit's "USD 35-40M run rate" matched gross booking value at a ₹240 ticket.
**I retract that.** Later disclosures put Snabbit's value per job near ₹113-130, which does not support it. The run-rate definition is not public.
FY25 Snabbit revenue is also corrected: ₹0.26 crore in the filed accounts, not ₹1 crore (that was a data-vendor figure).

## Part 1. What the reported numbers say (facts plus my arithmetic)
**1. Losses are about twice the order value.** In Q2 FY27 Snabbit reports 6.45M jobs, NTV ₹73 crore and an EBITDA loss of ₹145 crore (199% of NTV).
Urban Company's InstaHelp reports 6.2M orders, NTV ₹71 crore and an adjusted EBITDA loss of ₹174 crore, about 245% of NTV by my division.
Definitions differ (jobs vs orders, adjusted vs unadjusted EBITDA), so read these as the same order of magnitude, not a ranking.
Zomato's food delivery business never ran worse than -4.2% of net order value in its published FY22-FY26 series.

**2. Partners are far below the utilisation their earnings need (rough).** At ₹113 per job and a 69% payout share (Urban Company's 30-33% take rate used as a proxy),
earning ₹27,500 a month takes about 13.5 jobs a day. With "over 25,000" experts (company claim) and 6.45M jobs a quarter, the average is about 2.8 jobs per expert per day
(4.6 on the record 115,000-job day). Either many experts are part-time, or pay per job is well above what the order value covers. Reuters reports the platforms
fund worker pay out of pocket. This is a gap to test, not a finding. (`charts/utilisation_gap.png`)

**3. Three "size" measures for Snabbit that do not line up.** Filed revenue FY26: ₹12.25 crore. Company-reported NTV for one quarter (Q2 FY27): ₹73 crore.
The April 2026 "annualised revenue run rate": USD 35-40M, about ₹329-376 crore at the ₹94/USD implied by the Inc42 article.
At 40,000 jobs a day (March 2026) and ₹113-130 a job, annual gross value is only about ₹165-190 crore, below the run-rate claim.
Revenue is also smaller than other income (₹14.76 crore, mostly bank interest). The run-rate definition is not disclosed, so quote only filed revenue as revenue.

**4. A listed company's "profit" can be a tax item.** Urban Company's FY25 PAT was ₹239.8 crore, but profit before tax was ₹28.6 crore.
The annual report shows a ₹211.2 crore tax credit; 239.8 minus 211.2 equals 28.6 exactly. The business was marginally profitable before tax, not by ₹240 crore.

## Part 2. Scenarios (PROJECTIONS, not facts)
Starting point: Q2 FY27 reported figures. Everything else is an assumption, listed at the top of `model.py` as visible inputs.

Mechanics, per quarter: jobs grow at a rate that fades 15% each quarter (A0). Order value per job grows or shrinks (A3). The variable loss per job
falls by a fixed ₹ amount each quarter (A4: density and utilisation). Higher order value drops straight to margin. Fixed costs grow (A5).
I assume 30% of today's loss is fixed cost (A1, Snabbit) and 20% (B6, InstaHelp). Nobody discloses this split.

| Scenario | Jobs growth (qtr, fading) | Order value / qtr | Loss per job falls by (₹/qtr) | Core UC EBITDA growth |
|---|---|---|---|---|
| Bear | 8-10% | -3% | 8 (Snabbit), 15 (UC) | 5% |
| Base | 18-22% | +1-2% | 18 (Snabbit), 35 (UC) | 12% |
| Bull | 30-35% | +3-4% | 30 (Snabbit), 55 (UC) | 20% |

Bear means a price war (InstaHelp's order value fell from ₹138 to ₹114 in one quarter in the company's own words). Bull means density and price discipline work.
Anchor for pace: Snabbit says burn per job fell by more than ₹100 in one quarter to below ₹250, then to about ₹225 by my division. UC's InstaHelp loss per order fell ₹346 to ₹279.

| Company | Scenario | Quarter EBITDA turns positive | Cumulative quarterly losses to then (₹ crore) | Peak quarterly loss (₹ crore) |
|---|---|---|---|---|
| Snabbit | Bear | not within 12 quarters | 2,142 | 200 |
| Snabbit | Base | not within 12 quarters (about -10 by Q2 FY30) | 1,010 | 148 |
| Snabbit | Bull | Q4 FY28 | 499 | 145 |
| Urban Company, consolidated | Bear | not within 12 quarters | 1,520 | 150 |
| Urban Company, consolidated | Base | Q4 FY28 | 501 | 144 |
| Urban Company, consolidated | Bull | Q2 FY28 | 284 | 144 |

**What this implies (conditional on the assumptions):**
- Urban Company guides to consolidated adjusted EBITDA breakeven by Q3 FY28. My base case lands one quarter later, the bull case earlier, the bear case misses.
  Its cash and treasury investments were ₹1,901 crore at end Q2 FY27, with up to ₹2,500 crore more approved by the board. That covers the burn in all three cases.
- Snabbit's base-case burn of ₹1,010 crore is about twice its April 2026 Series D (₹527 crore). Only the bull case fits inside it. Its cash balance is not public, so I
  cannot say how much runway remains. Base and bear imply another raise.
- Results are fragile. In `data/out_snabbit_sensitivity.csv`, changing only the assumed fixed-cost share or the pace of improvement moves Snabbit's breakeven from Q1 FY29 to beyond 12 quarters.
  Scale alone does not break even if most of the loss is variable per job. Pay, price and utilisation have to change.

**What drives the result (one assumption at a time, Snabbit base case, `charts/tornado_snabbit_burn.png`, `data/out_snabbit_tornado.csv`):**
| Assumption changed | Range tested | 12-quarter burn (₹ crore) |
|---|---|---|
| Job growth per quarter | 10% to 30% | 1,015 to 1,073 |
| Order value per job, per quarter | -2% to +6% | 1,503 to 711 |
| Loss per job falls by (₹ per quarter) | 8 to 30 | 1,936 to 624 |
| Fixed-cost growth per quarter | 2% to 10% | 877 to 1,255 |
Base case is ₹1,010 crore. Burn against Series D (₹527 crore): bear 4.1x, base 1.9x, bull 0.95x (`data/out_funding_coverage.csv`).
Model check: quarter 0 reproduces the reported ₹145 crore loss (the script asserts this), and `validate.py` checks the arithmetic identities used in the text.

**What might happen but is not modelled (speculation, no source):** consolidation or a rival's exit, a price rise across the category, a funding drought for unlisted players,
or regulation of gig-worker pay. JM Financial (via Mint) notes Urban Company's raise could discourage private funding of rivals.
**Signals that would update the view:** order value per job, loss per job, jobs per expert per day, cash balances, and whether UC keeps its Q3 FY28 target.

## Part 3. Compared with Zomato and Swiggy
| | Zomato (food delivery) | Swiggy | Urban Company | Snabbit |
|---|---|---|---|---|
| Start | Delivery launched 2015 | n/a here | Founded 2014 | Founded 2024 |
| Listed | July 2021 (IPO at ₹76, still loss-making) | Nov 2024 (loss-making) | Sep 2025 (₹103 issue price, 103.6x subscribed) | No |
| First profit | Q1 FY24 net profit ₹2 crore (first ever); adjusted EBITDA positive FY24 | Net losses every year FY22-FY25 | FY25 adjusted EBITDA ₹11.1 crore, PBT ₹28.6 crore | Not yet |
| Years to first positive adjusted EBITDA | about 9 | not yet in sources read | about 10 | 2.6 and counting |
| Margin today | Food delivery 5.3% of NOV (FY26) | FY25 adjusted EBITDA -₹1,911 crore | Core positive, InstaHelp deeply negative | -199% of NTV (Q2 FY27) |

- Zomato's own words in May 2024: "Investments in category creation now largely behind us", about nine years after launch. The market creation phase was long and loss-making, and it ran through a stock market listing.
- The quick-commerce analogue is faster: Blinkit reached adjusted EBITDA break-even in Q3 FY26, about 3.4 years after Zomato consolidated it in August 2022, and targets 5-6% of NOV in steady state.
- Scale of losses: Snabbit's ₹145 crore quarterly EBITDA loss is similar in size to Zomato's whole-company FY23 adjusted EBITDA loss per quarter (₹783 crore a year, about ₹196 crore). Different definitions, same order of magnitude.
- Margin depth: Zomato food delivery went from -4.2% to +5.3% of NOV over four years. Instant home services start about 50 times deeper in the red. That gap, not the growth rate, is the main question.
(`charts/margin_path_vs_zomato.png`, `charts/zomato_swiggy_net_profit.png`, `charts/years_to_profit.png`)

Why the comparison is imperfect (my analysis): food delivery earns commission from restaurants and has a fleet that can carry several orders at once. Home services pays an expert for time at the customer's home.
That is why utilisation (Part 1, point 2) is the lever to watch.

## Part 4. Listed versus unlisted: Urban Company and Snabbit
| | Urban Company (listed Sep 2025) | Snabbit (Maestroedge Solutions, private) |
|---|---|---|
| Regular numbers | Quarterly results, shareholder letter with Q&A, annual report, investor KPI book | Annual accounts filed with the Registrar of Companies. FY26 accounts surfaced in Oct 2026 |
| Between filings | Company guidance (breakeven by Q3 FY28, ₹1,000 crore adjusted EBITDA by FY31) | Founder posts and press KPIs (jobs, NTV, "burn per job", "ARR"), unaudited, company-defined |
| What it shows | Core business separate from InstaHelp: core profitable, InstaHelp loss ₹174 crore. Cash ₹1,901 crore | Fast volume growth: 115,000 jobs in a day, over 100 micro-markets. FY26 revenue ₹12.25 crore, net loss ₹167.75 crore |
| What it does not show (in sources read) | Per-expert utilisation, fixed vs variable cost split | Cash balance, contribution margin, audited quarterly trend, definition of "ARR" |
| Funding | IPO ₹1,900 crore; board approved up to ₹2,500 crore more | VC rounds, USD 112M total; USD 56M Series D in Apr 2026 at about USD 350M (broker estimate) |
| Scrutiny | Brokers (JM Financial rates it "Reduce", target ₹160), share price, quarterly calls | Investors with private access, press |

**Incentives (my analysis, not sourced):** a listed company is judged every quarter against its own guidance, so it publishes a profit target it can miss.
An unlisted company is judged at its next funding round, which favours growth milestones such as daily jobs and a falling "burn per job".
Neither set of numbers is wrong for that reason. They answer different questions, and the unlisted ones are harder to check.

## Method limits (read before sharing)
- Snabbit and Pronto take rates are assumed equal to Urban Company's 30-33%. Not disclosed.
- Expert counts are "over 25,000" (a company claim); utilisation is therefore rough.
- Variable and fixed cost splits are assumptions (A1, B6). The sensitivity table shows how much they matter.
- Swiggy FY22-FY23 losses come from an IPO note in ₹ million; FY24 is shown on a different (restated) basis in other sources. Swiggy FY26 was not read.
- NTV, NOV and GOV are different measures at different companies. Jobs and orders are not identical either.
- Snabbit FY26 figures were read from press reports of the filed accounts, not the filing itself.
- The ₹94/USD rate is implied by one article (₹527 crore for USD 56M), not a market quote.

- The model is deterministic and has no probability weights. Bear, base and bull are illustrative paths, not a probability distribution. I did not backtest it: there are too few quarters of history.
- "Burn" here is cumulative negative EBITDA. It ignores working capital, capital expenditure, interest income and stock-based pay.
- Swiggy FY24 net loss is ₹2,350 crore in results coverage but about ₹2,313 crore in the Anand Rathi IPO note (restated basis). The chart uses the results figure; FY22-23 come only from the IPO note.
- Snabbit's Series D and valuation come from press and a broker estimate, not a filing.

## Repository layout
`data/sourced_metrics.csv` and `data/benchmarks_zomato_swiggy_uc_snabbit.csv`: sourced facts. `data/timeseries_benchmarks.csv`: the Zomato and Swiggy series used in the charts. `data/out_*.csv`: generated by the scripts, do not edit.
`validate.py`: data and arithmetic checks. `analysis.py`: descriptive calculations. `model.py`: scenarios, sensitivity, tornado. `benchmarks.py`: Zomato/Swiggy charts. `run_all.sh`: runs everything in order and stops if a check fails. `requirements.txt`: Python packages.

## Run
`pip install -r requirements.txt` then `./run_all.sh`. Edit the assumption blocks in `model.py` and rerun to see another case.

## What this repo shows, and what it does not
Shows: sourcing with a grade and date per figure, separation of facts from projections, reconciliation checks, a scenario and sensitivity model with visible assumptions, and written limitations.
Does not show: access to private data, a company model with a balance sheet and cash flow, or a forecast validated against outcomes.

## Next steps I would take
Read the Snabbit FY26 filing directly instead of press reports, add a cash and runway layer, test the take-rate assumption against Pronto's and Snabbit's disclosures when available, and refresh the numbers each quarter.

## Author's note
Built with AI assistance for research and code. Author reviewed and is responsible for all claims.
