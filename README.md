![CEO Office toolkit](docs/hero-en.png)

# CEO Office toolkit

**Live demo:** https://ferdinandozcc.github.io/ceo-office-toolkit/

How a CEO office turns a strategic question into a decision the leadership team can take, and then keeps the follow-through on track.

The case is fictional. Meridian Health Access is a health access company deciding where to launch demand aggregation for medicines first. The country data is real (World Bank, 2023).

**The answer the toolkit reaches:** launch in Nigeria and Kenya, subject to a registration check. Zambia and Rwanda are flagged because the year 3 plan would need too large a share of their market.

**If you have five minutes:** open [Company rhythm](https://ferdinandozcc.github.io/ceo-office-toolkit/#rhythm) for how decisions become commitments with an owner and a date, then [Investors](https://ferdinandozcc.github.io/ceo-office-toolkit/#investors) and change a number in the monthly update to see the check block it.

## What is inside

| Tab | What it shows |
|---|---|
| Research agenda | One prioritised list of strategic questions. Priority is value times urgency divided by effort. |
| Market sizing | Top-down and bottom-up sizing built independently, then compared. Every figure is tagged as evidence or assumption. Three scenarios and live sliders. |
| Country assessment | Seven countries scored on market size, ability to pay, out-of-pocket share and external funding, with adjustable weights. Factors not yet validated are held neutral. |
| Decision paper | A one-page memo generated from the model, with the recommendation, evidence, sensitivity checks, risks and the decisions requested. |
| Execution | The recommended launch turned into workstreams with owners, milestones, dependencies and decision points, and a strategy scorecard against target. |
| Company rhythm | The leadership cadence (weekly priorities, monthly review, quarterly objectives, board), this week's priorities, Q1 objectives with progress, and a commitments register that flags anything without an owner or a date. |
| Investors | Series A pipeline with stale conversations flagged, the company metrics every update is built from, data room readiness by section, and a monthly investor update that is blocked if it quotes a number not in the metrics. |
| Meeting prep | One-page briefs for a hospital group, an investor and a partner meeting, with follow-ups that feed the commitments register, and a check of incoming requests against the quarter's objectives. |
| CEO office operations | Decision log, an action tracker that surfaces overdue items first, a grants tracker that drafts the next funder update from the data, and a one-page CEO briefing note for a funder call. |
| Sources | The four World Bank indicators used, with links. |

## Method

- **Top-down** = population × health spending per head × medicines share × share bought by facilities we can serve.
- **Bottom-up** = facilities signed up by year 3 × annual orders per facility, scaled by each country's spending per head against the median.
- **Implied share** = bottom-up ÷ top-down. If the plan needs more than the cap (10% by default), the country is flagged: either the market is smaller than it looks or the plan is too ambitious there.
- **Country score** = weighted average of factors scaled from 0 to 5. Regulatory ease and route to market stay at a neutral 3 until validated in country.
- **Sensitivity** = the memo removes each evidence factor in turn and reports whether the top two countries change.

## Data

World Bank World Development Indicators, 2023:
`SP.POP.TOTL`, `SH.XPD.CHEX.PC.CD`, `SH.XPD.OOPC.CH.ZS`, `SH.XPD.EHEX.CH.ZS`.

## Run it

It is a single static HTML file with no build step and no dependencies. Open `docs/index.html` in a browser, or serve the `docs/` folder with GitHub Pages.

---

Built by Ferdinando Zanardi. Fictional company and grants; the method is the point.
