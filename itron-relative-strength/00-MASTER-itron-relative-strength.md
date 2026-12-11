# Itron vs small-caps, the market, and the metering "sector"

**Relative-strength & correlation study — ITRI vs IJR / SPY / QQQ + BMI / Landis+Gyr / Xylem / SIMS**
Data through **2026-12-08**. Price series only (Refinitiv `TRDPRC_1`, i.e. close). Built from the 8 `.xlsx` files uploaded to this repo.

---

## TL;DR — the one-paragraph answer

Over **20 years Itron has been a bad compounder** — up ~110% while small-caps (IJR) did +309%, the S&P +412% and the Nasdaq-100 +1,387%, with a brutal −75% drawdown along the way. But Itron **doesn't lag steadily — it beats small-caps in short, violent bursts** and lags in between (it's ahead only ~44% of the time on a 6-month basis). We are **in one of those bursts right now, and it's only ~2 months old.** Itron trailed small-caps by 30–50 points for most of late-2025/early-2026, bottomed on a relative basis in **April 2026 (−54pp over 6M)**, crossed back above the line in **October 2026**, and is now **+28pp ahead over the trailing 6 months** (+26% vs IJR −1.5%). Importantly, **this is not the whole "sector" — it's specifically the smart-metering/AMI names.** Itron, Badger Meter and Landis+Gyr all ripped over the last 6 months (+15% to +28%) *while Xylem (water, −9%), the broad smart-infra ETF SIMS (−5%) and the whole market (−2% to −9%) fell.* So the pattern you're seeing is real, but it's an **AMI-meter re-rating**, not "infrastructure" as a block — and it's a recent momentum move, not a long-run structural edge.

> ⚠️ You mentioned **ACES** (ALPS Clean Energy ETF) — no ACES file made it into the upload. Everything below excludes it. Drop the file in and I'll fold it in.

---

## What the data is (and its limits)

| Ticker | Name | History in file | Note |
|---|---|---|---|
| ITRI | **Itron** | 2006-12-08 → 2026-12-08 (~20y) | what you own |
| IJR | iShares Core S&P Small-Cap | ~20y | "small caps" |
| SPY | S&P 500 | ~20y | "the market" |
| QQQ | Nasdaq-100 | ~20y | "Nasdaq" |
| BMI | **Badger Meter** | 2018-03 → (~8.6y) | AMI water meters |
| LANDI.S | **Landis+Gyr** | 2018-03 → (~8.6y) | Swiss-listed, smart grid/meter |
| XYL | **Xylem** | 2018-03 → (~8.6y) | water (owns Sensus metering) |
| SIMS | SPDR S&P Kensho Intelligent Structures | 2017-12 → (~8.6y) | broad "smart infrastructure" ETF |

**Caveats, so the numbers aren't over-read:**
- **Price only, not total return.** No dividends reinvested. ITRI pays none, so it's barely affected; SPY/IJR/XYL get modestly understated. Fine for *pattern/relative* work, which is what you asked.
- The four meter/water names only go back to **2018**, so any "max" that includes them starts in 2018, not 2006. Long-run (20y) comparisons are **ITRI/IJR/SPY/QQQ only**.
- Landis+Gyr is a **Swiss (SIX) listing** in CHF — some of its "low correlation" is currency + different trading calendar, not just idiosyncrasy.

---

## 1. The long game: Itron has been a laggard

![20-year cumulative](charts/01_20y_cumulative_log.png)

Growth of $1 over the full 20 years (log scale):

| | ITRI | IJR | SPY | QQQ |
|---|---|---|---|---|
| **Total price return** | **+110%** | +309% | +412% | +1,387% |
| **CAGR** | **3.8%** | 7.3% | 8.5% | 14.4% |
| **Annualized vol** | **41.9%** | 23.9% | 19.6% | 22.3% |
| **Max drawdown** | **−74.8%** | −58.9% | −56.5% | −53.6% |

Itron took on **nearly double the volatility of small-caps for half the return** and a worse drawdown. If you'd owned it since 2006 you'd have underperformed even the small-cap index, let alone the S&P. This is the backdrop you have to keep in mind: **Itron is a high-beta, deeply cyclical single stock, not a steady compounder.** Its beta is ~1.1 to the S&P and ~1.0 to small-caps over the full history.

## 2. But recently it's been winning — and only recently

![5-year cumulative](charts/02_5y_cumulative.png)

Zoom in and the story flips. Over **5 years ITRI +58%** beats IJR (+19%) and SPY (+54%); over **3 years +47%** edges IJR (+36%); and over the **last 6 months it's been a different animal entirely.** Returns by window:

| Window | ITRI | IJR | SPY | QQQ |
|---|---|---|---|---|
| 5Y | **+58%** | +19% | +54% | +63% |
| 3Y | **+47%** | +36% | +57% | +66% |
| 1Y | +7% | +13% | +6% | +4% |
| **6M** | **+26%** | −1.5% | −2% | −9% |
| **3M** | +7% | −5% | −5% | −10% |
| **1M** | +3% | −4% | −4% | −4% |
| **YTD 2026** | +9% | +13% | +6% | +6% |
| **MTD (Dec)** | −0.6% | −1.4% | −2.0% | −3.0% |

Read the 1-year vs 6-month rows together: **over the full year Itron is roughly a market performer and slightly behind small-caps — but the entire year's work (and then some) happened in the back half.** The first half of 2026 it was *losing*; the last ~6 months it decoupled upward hard while small-caps and the Nasdaq rolled over. **Month-to-date in December it's down less than everything else** (−0.6% vs market −2% to −3%) — holding up while the market pulls back.

## 3. "When does Itron beat small-caps?" — the regime chart

This is the heart of your question. The rolling **6-month relative return (ITRI minus IJR)** is an oscillator, not a trend:

![Rolling 6m relative return](charts/04_rolling6m_relative.png)

- Blue (ahead) and orange (behind) **alternate in big chunks** — Itron's outperformance comes in **bursts of roughly 6–18 months, then gives a lot of it back.**
- Itron is ahead only **~44% of the time**; the mean 6-month relative return is **slightly negative (−1pp)**. So "beats small caps" is the *exception*, not the base case.
- **The signal in it:** the extremes mean-revert. The deepest *under*performance troughs (2010–11, 2021, and **April 2026 at −54pp**) have each been followed by sharp Itron recoveries. We just had that: relative performance bottomed in spring 2026, turned up, and **crossed zero in October 2026**. Current reading **+28pp and rising** — early-to-mid in a typical up-cycle, but no longer cheap/oversold on a relative basis.

> **Important refinement — see [`09-rising-floor-regime-test.md`](09-rising-floor-regime-test.md).** This oscillator and its "fade the extreme" reading are calibrated on the 2008–2021 regime, when Itron's relative-strength mean was *declining*. That mean **inverted at mid-2022** (ITRI÷IJR trend went −9%/yr → +8%/yr; absolute price now makes higher lows $42→$57→$82). So the reversion now happens around a *rising* mean — the "past the oversold part" caution below should be held loosely, and the real add/trim signal is whether the *next* relative pullback makes a **higher low** (regime intact) or breaks the 2022–26 washout zone (regime in question).

### Annual scorecard — the lumpiness in one picture
![Annual bars](charts/05_annual_bars.png)

Itron's big outperformance years vs small-caps: **2007 (+87pp), 2016 (+49), 2019 (+57), 2023 (+35), 2024 (+37)**. Its worst: **2010 (−43), 2013 (−47), 2021 (−53), 2025 (−19)**. Notice the up-years cluster around new-product / spending cycles and recoveries off washouts; the down-years are the digestion periods after. **2026 is shaping up as another "turn" year** — flat-to-behind for the year, but inflecting up into year-end.

### Is Itron a defensive place to hide? **No.**
A tempting misread of "ITRI holding up while the market falls" is that it's defensive. The history says otherwise: its **downside capture vs SPY is 1.17 and upside capture 1.19** — it's just *high-beta both ways*. And over the **last 12 months, on days the S&P fell, ITRI dropped −0.89% vs small-caps' −0.55%** — it actually fell *more* than small caps on down days. So the recent outperformance is **thematic/stock-specific strength on the up-moves, not downside protection.** Don't own it expecting ballast.

## 4. Is it "the same story across the whole sector"? — partly

![Sector cohort since 2018](charts/03_sector_cohort_2018.png)

Since 2018 the "metering/water/infra" names have gone **wildly different places**: Badger Meter **+256%**, small-caps +79%, SIMS +49%, Itron +48%, Xylem +30%, **Landis+Gyr −21%.** That is *not* one trade. Badger has been the quality compounder of the group; Landis has been a value trap; Itron and Xylem are middling-but-choppy.

**Where the "same story" *is* real is the last 6 months**, and only for the AMI-meter trio:

![Recent windows](charts/07_recent_windows.png)

| Trailing | ITRI | BMI | Landis | — | XYL | SIMS | IJR | SPY | QQQ |
|---|---|---|---|---|---|---|---|---|---|
| **6M** | +26% | +26% | +15% | — | −9% | −5% | −1.5% | −2% | −9% |
| **3M** | +7% | +28% | +22% | — | −9% | −1% | −5% | −5% | −10% |

**Itron, Badger and Landis up double-digits while Xylem, SIMS and the market are down.** So the thing you're noticing — "they all move the same" — is true for the **pure smart-meter / grid-edge AMI names in this specific window**, and it's them *decoupling from* water (Xylem) and from broad infrastructure (SIMS). That points to a **sub-sector catalyst** (AMI/grid-edge demand, utility capex, AI-datacenter grid strain narrative) re-rating the meter makers, rather than a generic "infrastructure" bid.

### Correlation — the nuance that matters
![Correlation heatmap](charts/06_corr_heatmap.png)

Daily-return correlations (since 2018):

- ITRI's correlation is **highest with SIMS (0.61) and small-caps/IJR (0.60)** — it trades like a volatile small-cap first, a "smart-infra" name second.
- ITRI vs **Badger 0.43**, vs **Xylem 0.46**, vs **Landis just 0.26.** So even the names moving together *in magnitude* over 6 months are **loosely coupled day-to-day.** That's the key subtlety: **they share a slow thematic trend, not daily co-movement.** Landis is the loner of the group (Swiss listing, own cycle).
- These correlations are **falling**: ITRI↔IJR dropped from ~0.60 (full) to **0.47 (1Y)**, and ITRI↔QQQ from 0.44 to **0.26**. Rolling 90-day correlation confirms Itron has **decoupled from tech in particular** (1-year beta to QQQ collapsed from ~0.9 to 0.48).

![Rolling correlation](charts/08_rolling_corr.png)

## 5. So, net-net (for someone who owns ITRI)

1. **Recently outperforming the market? Yes — but only since ~October 2026.** For most of the prior year it was lagging. The win is real but young and momentum-driven.
2. **Beating small-caps?** Right now by a lot (6M +28pp). Historically that's a *minority* state that mean-reverts — **but** the mean it reverts around turned up at mid-2022 (14-yr relative downtrend → uptrend; higher absolute lows). So treat it as reversion around a *rising* floor, not a spike to fade (see `09-rising-floor-regime-test.md`). Still choppy — vol and drawdowns have not compressed, so the reversions remain violent.
3. **Same story across the sector?** Only for the **AMI-meter trio (ITRI/BMI/Landis)** and only in this window. Badger is the long-run winner; Xylem and Landis march to their own drums. Treat it as a **sub-theme**, not a monolith.
4. **It is not defensive — and for an accumulator that's fine.** High beta both directions; it fell *more* than small-caps on down days this year. If you're adding on dips (not looking for ballast), the volatility is the feature — and the dips have been bottoming at progressively higher prices ($42→$57→$82).
5. **What to watch as the signal:** the 6-month ITRI−IJR oscillator (chart 4 / `data/rolling6m_itri_minus_ijr.csv`). History says fade it near **+40 to +60pp** extremes and get interested near deep-negative troughs. We're at +28 and rising.

---

### Files
- `charts/` — the 8 figures above (PNG).
- `data/price_panel_8tickers.csv` — aligned daily closes, all 8.
- `data/annual_returns.csv` — calendar-year price returns.
- `data/rolling6m_itri_minus_ijr.csv` — the regime oscillator series.
- `data/window_returns.json` — the trailing-window return table.

*Caveat recap: price returns (no dividends); meter/water/infra names only since 2018; Landis+Gyr is CHF/SIX-listed; no ACES file in the upload.*
