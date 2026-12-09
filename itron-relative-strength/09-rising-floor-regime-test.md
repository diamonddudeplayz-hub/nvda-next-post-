# Does the tape support the "rising software floor"? — regime test

*Follow-up to the main study. Written to directly test the thesis refinement: that the growing software base raises Itron's **floor**, so the historical "burst-and-revert" relative-strength pattern should be converting into **durable higher-lows compounding** — not just another momentum spike that fully mean-reverts.*

**Short version:** the tape **partly corroborates** the rising floor, and it's worth being exact about which part — because two of the four tests pass and two don't, and the two that don't are *expected* to fail if the thesis is right (the market hasn't re-rated yet).

![Relative-strength regime](charts/09_relative_strength_regime.png)

---

## The four tests

### 1. Relative-strength *trend* vs small-caps — ✅ **inverted at mid-2022**
Fitting a log-linear trend to the ITRI÷IJR price ratio:

| Regime | ITRI ÷ IJR trend | ITRI ÷ SPY trend |
|---|---|---|
| 2008 → mid-2022 (14 years) | **−9.3%/yr** (the long bleed) | −9.0%/yr |
| mid-2022 → now | **+8.4%/yr** | +0.4%/yr (stopped bleeding) |

This is the single best piece of tape evidence for the refinement. The **14-year relative downtrend ended and reversed**, and it did so *at the same time* the fundamental story turned (FY21–22 restructuring, margin inflection, the software mix starting to matter). That is a **regime change in the trend**, not merely a burst inside a declining channel. My earlier "fade-the-extreme" framing was calibrated on the 2008–2021 flat/declining regime — if the mean is now *rising*, those fade bands shift up and the rule has to be loosened. **You were right to push on this.**

### 2. Absolute-price floor — ✅ **higher lows**
Each selloff since the 2022 washout has bottomed at a **progressively higher price**:

`$42 (Sep-22) → $57 (Oct-23) → $82 (May-26)`

That is a textbook rising floor in the actual stock. The drawdowns you want to buy have been landing higher each time — which is exactly the accumulation setup (add <$92, truck <$82), and it's why the <$82 level now means something structurally, not just chart-wise.

### 3. Volatility compression — ❌ **not yet**
Rolling 1-year annualized vol by year: `2023 45% · 2024 40% · 2025 35% · 2026 42%`. Still ~40%, right on its 20-year average. A business that had genuinely re-rated into a stable software compounder would show *falling* vol. It hasn't.

### 4. Drawdown compression — ❌ **not yet**
Worst trailing-1y drawdown by year: `2023 −28% · 2024 −14% · 2025 −33% · 2026 −44%`. Still cutting deep. No evidence the drawdowns are getting shallower.

---

## Why tests 3 & 4 failing actually *fits* the thesis

This is the reconciliation. If the market had already recognized the software floor, you'd see all four: rising relative trend, higher price lows, **and** compressing vol/drawdowns — and the stock would be at 18–20x, not 13x. The whole thesis is that **the fundamental floor is rising ahead of the market pricing it.** So the *expected* signature, mid-re-rate, is precisely:

- **Fundamentals leaking into price** → rising relative trend (✅ test 1) + higher absolute lows (✅ test 2),
- **Market still treating it as a volatile hardware cyclical** → vol and drawdowns unchanged (❌ tests 3 & 4).

That is exactly the pattern in the data. The tape is consistent with *"regime change underway, not yet repriced"* — which is the opportunity, not a contradiction of it. Vol/drawdown compression would be the *confirmation* signal that the re-rate has happened and the easy money is largely made.

## The honest caveat (where I don't fully concede)

The relative-strength uptrend since 2022 is **real but choppy, not a clean staircase.** The ITRI÷IJR swing lows: `0.30 (Feb-22) → 0.33 → 0.44 → 0.62 (Jan-25) → 0.40 (Jun-26)`. The June-2026 pullback **undercut** the Jan-2025 low — so it made a higher low than the 2022 washout, but *broke* the 2023–25 rising-low sequence. And versus the **S&P**, the May-2026 low (0.315) essentially **retested the 2022 low (0.315)** — a double-bottom, not a higher low. So:

- vs **small-caps**: higher floor is visible (0.40 > 0.30). ✅
- vs **the broad market**: floor is flat, not yet rising. ⚠️

Translation: the reversion is still violent and can still take you back toward the prior washout zone — the mean it reverts *around* has turned up, but the amplitude hasn't shrunk. So "burst-and-revert" isn't dead; it's **reverting around a rising mean instead of a falling one.** That's a materially better setup than 2008–2021, but it's not yet "stable compounder."

## What this changes in how to read the tape (updates the main study)

1. **Drop "past the oversold part, fade the +40/+60 extreme" as a hard rule.** It was calibrated on the old declining regime. In a rising-mean regime the same +28pp reading is less overextended than it used to be.
2. **The operative add/trim signal is the *shape of the next relative pullback*, not an absolute oscillator level:**
   - Next ITRI÷IJR pullback makes a **higher low** (holds above ~0.40, and ideally above the prior swing) → regime intact, **add** is confirmed.
   - Next pullback **breaks below the 2022–2026 washout zone** → the rising-floor thesis is in question on the tape, size down.
3. **Watch for vol/drawdown compression as the *late* confirmation.** The day ITRI starts drawing down −15/−20% instead of −40% is the day the market has re-rated it — and the day the deep-value adds stop showing up.
4. **None of this is fundamental confirmation.** The leading indicators remain the ones in the thesis (Q4 gross margin in February, ARR adds, the Investor Day). The tape is a *risk-sizing and timing* overlay — it now says the backdrop shifted in your favor at mid-2022, which is a reason to hold the add-on-dips plan with more conviction, not a reason to treat the stock as de-risked.

---

### Data
- `data/ratios.csv` — ITRI÷IJR and ITRI÷SPY daily price ratios (built in `scratchpad` from the panel).
- Swing lows, trend fits, rolling vol and drawdown computed from `data/price_panel_8tickers.csv`.

*Price only, not total return. Trend fits are log-linear OLS on the price ratio; swing lows are monthly local minima. Not investment advice.*
