# GOOGL — Dec-17-2026 consensus refresh + quarterly trends (parsed from the new files)

Parsed from the 9 `Estimate Details GOOGL.O*.xlsx` files (dated 17-Dec-2026, TIKR/LSEG) and
`CF-Export-17-12-2026.xlsx` (quarterly fundamentals). The TIKR files have a malformed styles.xml,
so they were read via raw-XML extraction (`scratchpad/xparse.py`), same method as `_estimates_raw.json`.
All $ in millions unless noted.

## 1. The Dec-17 consensus barely moved vs the Nov-21 set

| Measure (Mean) | FY26E | FY27E | FY28E | FY29E | FY30E | vs Nov-21 draft |
|---|---|---|---|---|---|---|
| EBITDA | 230,670 | 305,690 | 397,789 | 471,633 | 551,863 | ~unchanged (was 230.7/305.7/399.3) |
| CFO | 195,901 | 275,659 | 360,878 | 444,499 | 525,037 | ~unchanged (was 196.5/276.6/363.6/444.5) |
| Capex (direct file) | 200,965 | 327,363 | 375,365 | 313,085 | 297,870 | matches the "direct-capex" path (201/327/375/313/298) |
| Financing CF | +103,157 | +3,209 | −11,169 | −23,905 | −21,269 | 2026 is the big raise year, then normalizes |

Implied FCF (CFO − direct capex): −5 (26) / −52 (27) / −14 (28) / **+131 (29)** / **+227 (30)**.
Same shape as the reverse-DCF "direct-capex path." **Estimates held while the price sat at the low —
the de-rate is multiple compression, not estimate cuts, and that is still true a month later.**

## 2. Share count — the dilution flip (file 5, "Number of Shares Outstanding")

| | 2018 | 2021 | 2023 | 2025A | 2026E | 2027E | 2028E | 2030E |
|---|---|---|---|---|---|---|---|---|
| Shares (M) | 14,077 | 13,553 | 12,722 | 12,230 | 12,330 | 12,451 | 12,558 | 12,661 |

- Shares **shrank ~13%** from the 2018 peak to 2025 (steady buybacks).
- Consensus now has them **rising ~0.8–1%/yr** (12,230 → 12,661 by 2030), i.e. **~+2.7% by 2028E**.
- Cause: buybacks went to **zero** in 2026 (was $5.5B in Q4'25 alone), and Alphabet issued
  common stock (+$42.9B 9mo'26) plus a mandatory convertible preferred ($19.1B, 6.25%, converts later).
- So the per-share tailwind from shrinking share count has reversed to a mild dilution headwind.

## 3. Quarterly trend — the core under pressure, Cloud inflecting (from the 4 call notes)

| Quarter | Consol. rev | Consol. op margin | Search growth | Services op margin | Cloud rev growth | Cloud op margin |
|---|---|---|---|---|---|---|
| Q4'25 | $113.8B (+18%) | 31.6%* | +17% | 41.9% | +48% | 30.1% |
| Q1'26 | $109.9B (+22%) | 36.1% | +19% | 45.3% | +63% | 32.9% |
| Q2'26 | $119.8B (+24%) | 34.0% | +17% | 41.8% | +82% | 35.6% |
| Q3'26 | $127.6B (+25%) | 31.8% | +12% | 40.7% | +103% | 36.2% |

*Q4'25 consol. margin dinged by a $2.1B Waymo SBC charge.

- **The two lines that matter move opposite ways.** Services operating margin rolled from the Q1 peak
  45.3% down to 40.7%, while Search growth slid +19% → +12%. That is the monetization pressure, in
  disclosed numbers.
- **Cloud operating margin climbed every quarter** (30.1% → 36.2%), roughly doubling off the year-ago
  base. That is the offset, also disclosed.
- Both are company-reported, so they beat the third-party "sessions" estimates for tracking the thesis.

## 4. Depreciation — the charge EBITDA skips (CF-Export sheet3)

Depreciation of P&E, quarterly: Q1'24 $3.4B → Q4'24 $4.2B → Q3'25 $5.6B → Q2'26 $7.1B → **Q3'26 $8.4B**.
Annual: **$15.3B (2024) → $21.1B (2025) → ~$33B run-rate (Q3'26 annualized)**, guided to keep rising.

- Capex of ~$200B (2026) on mostly six-year server lives means the depreciation wave is still building.
- EV/EBITDA looks cheap partly because EBITDA is *before* this charge. The D&A is real and growing;
  it is only harmless if the capex earns a return above it. **The EBITDA-cheapness and the AI-return
  question are the same question**, which is the honest caveat to leaning on the multiple.

## 5. Paid clicks — what is and isn't available (CF-Export sheet5, Operating Metrics)

- TIKR carries **"Value of Paid Clicks Change – Total, %"**: Q3'26 **+8%**, Q1–Q2'26 **+13%**,
  2025 quarters **+2% / +4% / +7%**. The Q3'26 +8% sits in the zone of Wells Fargo's +9–10% paid-clicks
  estimate, so it corroborates it.
- **Google does NOT disclose query/session volume.** The "sessions +36%" figure is a third-party
  estimate (Wells Fargo), not a Google number, so a clean multi-year "sessions vs paid clicks spread"
  cannot be built from the filings. The disclosed monetization gauges are **Search ad-revenue growth**
  and **Google Services operating margin**; paid-clicks value change is corroboration, not a primary.
- Traffic Acquisition Costs (TAC), quarterly, are disclosed and rising ($12.9B Q1'24 → $16.4B Q3'26).

_Source files added to repo: `Estimate Details GOOGL.O*.xlsx` (9, 17-Dec), `CF-Export-17-12-2026.xlsx`.
Parse script: `scratchpad/xparse.py` (not committed; raw-XML reader for malformed-styles TIKR exports)._
