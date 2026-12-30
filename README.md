# CEO Office toolkit

<a href="https://ferdinandozcc.github.io/ceo-office-toolkit/"><img src="docs/header.gif" alt="A short tour: the decision paper, an update blocked for a wrong number, a meeting brief and an acquisition against its plan" width="100%"></a>

How a Chief of Staff runs a CEO's agenda, shown working on two fictional companies. The CEO leads the company. The Chief of Staff makes the agenda happen and closes every loop after the meeting ends.

**[▶ Open the live demo](https://ferdinandozcc.github.io/ceo-office-toolkit/)** · no install, works on a phone · switch between the two companies at the top of the page

**Related: [permeable](https://github.com/ferdinandozcc/permeable).** This toolkit takes the numbers in a decision paper as given and marks each one as evidence or assumption. permeable asks where one of those numbers comes from. It walks back from a number a company reports to its calculation, its data, the work that moves it and the team that does it, and it lists every question nobody has answered. The two share no code and use different fictional companies.

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/scorecard-dark.svg"><img src="docs/readme/scorecard-light.svg" alt="2 fictional companies, one CEO office, a health distributor and a group of 4 schools. 7 countries scored for the launch, on public data, with weights leadership can change. 2 acquired companies on a 100-day plan, 5 synergy lines against the deal case. 5 tenders and grants, go or no-go, by a rule agreed before anything is scored." width="100%"></picture>

## How it works

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/flow-dark.svg"><img src="docs/readme/flow-light.svg" alt="How a question becomes a decision that gets done. A question (where to launch, what to buy, which call to answer), Evidence (every figure tagged as evidence or assumption), A rule set first (go or no-go is agreed before the scoring), One page (a recommendation, what would change it, what to decide), Owners and dates (every decision is tracked until it closes)." width="100%"></picture>

Try it in the demo. Open [Investors](https://ferdinandozcc.github.io/ceo-office-toolkit/#investors), change a number in the monthly update and press *Check before sending*. The update is blocked because the number is not in the metrics.

## Use it for your company

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/adapt-dark.svg"><img src="docs/readme/adapt-light.svg" alt="Your rhythm. Weekly priorities, a monthly review and quarterly objectives, with every commitment given an owner and a date. Your weights. Markets and regions scored on weights leadership can move. The memo says which weight would change the answer. Your numbers. The data sits inside the page and every tab reads the same one, so two views never disagree. Your updates. An investor update is checked before it is sent. A number that isn&#x27;t in the metrics blocks it." width="100%"></picture>

## Try it

Open `docs/index.html` in a browser. It is a single static HTML file with no build step and no dependencies.

CI checks the page with `python tools/check_page.py` and the images in this file with `python tools/readme_art.py --check`.

Meridian Health Access and Halcyon Health Education do not exist, and every company and school figure is invented. The country and regional data is real and cited on the page.

## The detail

<details><summary><b>What this CEO office does, part by part</b></summary>

The CEO leads the company. The Chief of Staff makes the CEO's agenda happen and closes every loop after the meeting ends. Each row is part of that job, with a working example.

| Part of the job | What it means in practice | Open it |
|---|---|---|
| Run the company rhythm | Weekly priorities, a monthly review and quarterly objectives. Every decision and commitment is tracked with an owner and a date, and the register flags anything that has neither. | [Company rhythm](https://ferdinandozcc.github.io/ceo-office-toolkit/#rhythm) |
| Multiply the CEO's time | A one-page brief before each meeting that matters, follow-ups after it, and a check on every request for the CEO's time against the quarter's objectives. | [Meeting prep](https://ferdinandozcc.github.io/ceo-office-toolkit/#prep) |
| Fundraising and investors | The pipeline and its next steps, the metrics every update is built from, data room readiness, due diligence requests, the board pack and grants. | [Investors](https://ferdinandozcc.github.io/ceo-office-toolkit/#investors) |
| New opportunities and calls | Every call, tender or partnership checked against what the company has today. What is missing, what it costs to close and whether it closes before the deadline. The maximum the rules allow, go or no-go with a rule agreed in advance, and a handover to Operations with owners and dates. | [Opportunities](https://ferdinandozcc.github.io/ceo-office-toolkit/#opps) |
| Acquisitions and integration | Each acquired company against its Day 1, 30-day and 100-day plan. Synergies against the deal case, with a line flagged when it runs below 80% of where the timeline says it should be. One definition per metric before a group number reaches the board, the key people to keep, and a board line written from the same numbers. | [Acquisitions](https://ferdinandozcc.github.io/ceo-office-toolkit/#acq) |
| Run a portfolio of businesses | The same measures for every business unit against plan, and the monthly review with each unit's director prepared from those numbers. It opens with what went well, turns each red measure into a question and lists what the unit needs from the corporate centre. Each unit's P&L and funnel, what a price change does, and the synergies across units. | [Portfolio review](https://ferdinandozcc.github.io/ceo-office-toolkit/#review), [Schools](https://ferdinandozcc.github.io/ceo-office-toolkit/#schools) |
| Decide where to grow | Markets scored on real public data with weights leadership can change, and a memo that says which weight would change the answer and what to check before deciding. | [Where to open next](https://ferdinandozcc.github.io/ceo-office-toolkit/#expand), [Country assessment](https://ferdinandozcc.github.io/ceo-office-toolkit/#countries) |
| Strategic projects | A launch question taken from undefined to a researched decision and a plan with owners, ready to hand over. The hiring plan is tied to objectives. | [Research agenda to Execution](https://ferdinandozcc.github.io/ceo-office-toolkit/#agenda) |
| Communication | A weekly note to the team in the CEO's voice, a monthly investor update checked against the numbers, and briefs for external calls. | [Company rhythm](https://ferdinandozcc.github.io/ceo-office-toolkit/#rhythm), [Investors](https://ferdinandozcc.github.io/ceo-office-toolkit/#investors) |

</details>

<details><summary><b>A second company, an education group</b></summary>

The same office runs a second fictional company, **Halcyon Health Education**, a group of four health and sport schools. Use the company selector at the top of the [live demo](https://ferdinandozcc.github.io/ceo-office-toolkit/#schools).

| Tab | What it answers |
|---|---|
| [Schools](https://ferdinandozcc.github.io/ceo-office-toolkit/#schools) | Which schools make money, where each enrolment funnel leaks against the group, what a price change does to students and contribution, and which synergies across schools are already running. |
| [Portfolio review](https://ferdinandozcc.github.io/ceo-office-toolkit/#review) | The same six measures for every school against plan, and the preparation for the general manager's monthly hour with each school director. It opens with what went well, turns each red measure into a question, checks last month's commitments and lists what the school needs from the corporate centre. It also shows what a student is worth to the group when they come back for a second programme. |
| [Where to open next](https://ferdinandozcc.github.io/ceo-office-toolkit/#expand) | Spain's 17 regions scored on public data (FP students and private share from the Ministry of Education, population growth and nurses per head from INE) with adjustable weights. A memo recommends a region, says which weight would change the answer, and lists what to check before deciding. |

The school figures are invented. The regional data is real and cited on the page.

</details>

<details><summary><b>Seven things to open if you have five minutes</b></summary>

1. Open the [Overview](https://ferdinandozcc.github.io/ceo-office-toolkit/) for the week at a glance.
2. Open [Investors](https://ferdinandozcc.github.io/ceo-office-toolkit/#investors), change a number in the monthly update and press *Check before sending*. The update is blocked because the number is not in the metrics.
3. Open [Decision paper](https://ferdinandozcc.github.io/ceo-office-toolkit/#memo) to see a recommendation built from the model, with the evidence, the sensitivity checks and the decisions requested.
4. Open [Acquisitions](https://ferdinandozcc.github.io/ceo-office-toolkit/#acq). Two of five synergy lines are behind the deal case, and three of four group metrics stay out of the board numbers because the acquired companies count them differently.

5. Open [Opportunities](https://ferdinandozcc.github.io/ceo-office-toolkit/#opps). Two of five calls are a go. The ministry tender is a no-go because two requirements cannot be closed before its deadline, and the first grant draft asks for $36,000 less than the rules allow.
6. Switch to Halcyon Health Education and open [Portfolio review](https://ferdinandozcc.github.io/ceo-office-toolkit/#review). Every school has at least one measure below plan. The review with the director of Sport Science opens with student satisfaction, which is above plan, before three questions and one overdue commitment.
7. Open [Where to open next](https://ferdinandozcc.github.io/ceo-office-toolkit/#expand) and set the weight on market size to 10. The recommendation changes from Andalucía to Región de Murcia, and the memo says so.

</details>

<details><summary><b>The data, and what is real in it</b></summary>

Meridian Health Access does not exist. It aggregates medicine orders from health facilities in Africa to lower prices. Every company figure is invented. The country data in the market sizing is real (World Bank, 2023).

Halcyon Health Education does not exist either, and every school figure is invented. The regional data in Where to open next is real: vocational training students and private share by region, population growth and nurses per head. One caveat is flagged on the page, because the source gives two different figures for Madrid.

Within each company, all tabs read the same data, so they never disagree with each other.

</details>

<details><summary><b>En español</b></summary>

Cómo trabaja un Chief of Staff con la dirección, sobre dos empresas ficticias que se eligen arriba de la página.

En la primera, una empresa de distribución sanitaria, están el ritmo de la compañía, la preparación de reuniones, los inversores, la integración de dos empresas adquiridas, un proyecto estratégico de principio a fin y una pestaña de oportunidades. En la integración, cada empresa se sigue contra su plan de 100 días y cada sinergia contra el caso de la compra. En oportunidades, cada convocatoria, licitación o alianza se contrasta con lo que la empresa tiene hoy, se calcula lo máximo que permiten las bases, se decide con una regla fijada de antemano y, si sale adelante, se entrega a Operaciones con responsables y fechas.

La segunda es un grupo de cuatro escuelas de salud y deporte. Tiene la revisión mensual con cada director de escuela, preparada con las mismas métricas para todas, y la cuenta de resultados y el embudo de matrícula de cada escuela. También muestra qué hace un cambio de precio, las sinergias entre escuelas, lo que vale un alumno que vuelve para un segundo programa y dónde abrir el próximo centro con datos públicos reales de las 17 comunidades autónomas.

</details>

The four steps for opportunities, the strategic project tab by tab, the method and the data sources are in [DETAIL.md](DETAIL.md).

---

Built by Ferdinando Zanardi. Fictional companies, schools and grants; the method is the point.
