# CEO Office toolkit, the long version

The [README](README.md) is the short one. This file keeps the method behind the tabs and the sources of the real data.

## Opportunities, in four steps

The working tool for this tab is [bid-desk](https://github.com/ferdinandozcc/bid-desk), on real public tender data: requirements with quotes, solvency partners from award history, and contract obligations and spend tracked after the award.

1. **Requirements against what we have today.** Each requirement is either in place, in progress or missing, with the cost and the days to close it. A gap that cannot close at least 10 days before the deadline makes the opportunity a no-go for this round, and the reason is recorded.
2. **The maximum request.** Units in the plan × the rate the rules pay × the share the funder covers, capped by the rules. If the draft is below the maximum, the page says by how much, and how many more units would reach the cap.
3. **Go or no-go.** The rule is agreed before anything is scored. Eligible in time, an expected value of at least $3,000 per day of effort, and enough team capacity.
4. **Handover.** Each go becomes tasks with owners and dates, from closing the gaps to the kick-off with Operations after the award.

## The strategic project, in five tabs

The question of the quarter is where to launch first. The answer the toolkit reaches is Nigeria and Kenya, subject to a registration check. Zambia and Rwanda are flagged because the year 3 plan would need too large a share of their market.

| Tab | What it shows |
|---|---|
| 1 Research agenda | One prioritised list of strategic questions. Priority is value times urgency divided by effort. |
| 2 Market sizing | Top-down and bottom-up sizing built independently, then compared. Every figure is tagged as evidence or assumption. |
| 3 Country assessment | Seven countries scored on adjustable weights. Factors not yet validated are held neutral. |
| 4 Decision paper | A one-page memo generated from the model, with the recommendation, evidence, sensitivity checks, risks and the decisions requested. |
| 5 Execution | Workstreams with owners, milestones, dependencies and decision points, and a strategy scorecard against target. |

## Method

- **Top-down** = population × health spending per head × medicines share × share bought by facilities we can serve.
- **Bottom-up** = facilities signed up by year 3 × annual orders per facility, scaled by each country's spending per head against the median.
- **Implied share** = bottom-up ÷ top-down. If the plan needs more than the cap (10% by default), the country is flagged: either the market is smaller than it looks or the plan is too ambitious there.
- **Country score** = weighted average of factors scaled from 0 to 5. Regulatory ease and route to market stay at a neutral 3 until validated in country.
- **Sensitivity** = the memo removes each evidence factor in turn and reports whether the top two countries change.

## Data sources

- World Bank World Development Indicators, 2023: `SP.POP.TOTL`, `SH.XPD.CHEX.PC.CD`, `SH.XPD.OOPC.CH.ZS`, `SH.XPD.EHEX.CH.ZS`.
- Vocational training (FP) students and private share by region, 2024-25 advance data from the Ministry of Education, as tabulated by CCOO Madrid (April 2026).
- Population by region, INE, 1 January 2025 against 1 January 2024.
- Nurses per 1,000 inhabitants by region, INE, Estadística de Profesionales Sanitarios Colegiados 2025.
