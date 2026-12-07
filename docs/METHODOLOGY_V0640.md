# Release V0.6.40 — analytical and financial audit notes

## Observation windows and measures

- Month-end active headcount uses `headcount_flag = TRUE`. Voluntary turnover counts termination-month rows with voluntary leaver type, divided by summed month-end headcount exposure, multiplied by 12. Latest annual window: Oct 2025–Sep 2026.
- Reset comparison: Jan 2024–Mar 2025 versus Jul 2025–Sep 2026; exclude Apr–Jun 2025 rollout. Store results are observational and not causal. Departure-reason changes are counts over equal-length periods, not rate changes.
- First-year voluntary exit rates by external recruitment channel use fully observed hires (365 days of follow-up). Historical share of voluntary exits in the first year uses all voluntary exits as denominator; the measures are distinct.
- Time to fill: median for Filled and Offer Accepted requisitions. Offer acceptance: accepted offers / offers. Absence: working days lost / contracted available working days, by spell start date and matching shift; quarters are pooled across years. Pay gap: (male median hourly base pay − female median) / male median for active employees at Sep 2026; not a statutory pay gap or proof of unequal pay.

## Employee NPS

Count valid responses 0–10. Promoters = 9–10; detractors = 0–6; passives = 7–8. Score = 100 × (promoters − detractors) / all valid responses, including passives. Aggregate counts before calculating a score; do not average site scores. Report site-wave and other displayed groups only at n ≥ 10, including site/tenure cuts. All source responses are synthetic; small-group counts are retained solely for aggregate calculation in the demonstration data. No individual linkage exists.

| Wave | Valid responses | Promoters | Detractors | Company eNPS | Store eNPS |
|---|---:|---:|---:|---:|---:|
| October 2024 | 1604 | 507 | 573 | -4.11 | -11.26 |
| October 2025 | 1653 | 609 | 503 | +6.41 | +7.24 |
| June 2026 | 1691 | 580 | 500 | +4.73 | +7.90 |

Pearson correlation uses stores only, at least ten responses per site-wave, and voluntary turnover annualised over the following six complete calendar months. October 2024: n=52, r=-0.275; October 2025: n=55, r=-0.555; June 2026: incomplete follow-up. Correlation is not causation. The matched observations are available in the expandable analytical table.

## Financial scenarios

Observed annualised base payroll = sum of annual FTE-equivalent salary × contracted FTE for active Sep 2026 employees (£67,529,570.25). It is not an accounting-year expense. Default merit-review baseline: 320 eligible employees, £287,028.08 additional annual base payroll (FTE-adjusted). Criteria are proposed, not company policy. At 20% employer uplift, loaded cost = £344,433.70. Planning automatically applies the selected scenario employer uplift to the compensation initiative input only; other initiative inputs are total annual costs. Default input reflects company-wide merit-review baseline and does not auto-follow merit-review filters. Review portfolio inputs when changing planning scope. Cost is included once in the scenario budget.

Default economic cost per departure at 100% replacement: recruitment £1,500 + onboarding £800 + disruption £2,500 = £4,800. Replacement coverage applies only to replacement recruitment/onboarding costs. The default assumptions align across relevant models, but inputs are editable independently by workspace/scenario; the merit-review panel shows the selected planning employer uplift. These are not measured ledger costs. At the default portfolio targets (85 avoided departures), loaded portfolio cost £489,433.70 and estimated benefit £408,000, giving net -£81,433.70, ROI -16.6%, break-even 102 departures at full replacement. Avoided departures must be distinct; benefits not measured or monetised are excluded.

2027 scenarios use Sep 2026 as opening balance, linear planned and projected staffing, stable role/FTE mix, full-year pay uplift, and historical other-exit rate. Forecast exits are estimated against planned average headcount; vacancy feedback is not modelled. Target budget assumes sufficient hires to reach planned closing headcount. Projected budget uses forecast hires and midpoint of opening and projected closing headcount. Both include economic exit/disruption estimates, not just cash costs. Retention savings compare hiring/disruption against the same planned exposure at historical voluntary turnover, excluding payroll changes from vacancies; net benefit subtracts portfolio cost. Employer uplift is an editable proxy, not a statutory UK payroll model. No guarantees or causal estimates.

## Validation scope

Python checks and JavaScript rendering/model smoke tests on both frontend and standalone HTML. Browser navigation was blocked by the execution environment, so visual interaction verification in a normal browser remains pending. Synthetic data, DataDNA December 2026 challenge.
