# itron-relative-strength

Relative-strength & correlation study for **Itron (ITRI)** vs small-caps (IJR), the S&P 500 (SPY),
the Nasdaq-100 (QQQ), and the metering/water/infra cohort — **Badger Meter (BMI), Landis+Gyr,
Xylem (XYL), SPDR Kensho Intelligent Structures (SIMS)**.

Data: uploaded Refinitiv `TRDPRC_1` (close) series, through **2026-12-08**. Price only, not total return.

- **[00-MASTER-itron-relative-strength.md](00-MASTER-itron-relative-strength.md)** — the full write-up (start here).
- **[09-rising-floor-regime-test.md](09-rising-floor-regime-test.md)** — tests the thesis's "rising software floor" against the tape: relative-strength trend vs small-caps inverted at mid-2022 (−9%/yr → +8%/yr), absolute price makes higher lows ($42→$57→$82), but vol/drawdowns have not compressed (= fundamentals re-rating ahead of the market). Reconciles the "fade-the-burst" read with durable-growth.
- The fundamental case lives in [`../itron-thesis/00-MASTER-itron-thesis.md`](../itron-thesis/00-MASTER-itron-thesis.md).
- `charts/` — 9 figures.
- `data/` — aligned price panel, annual returns, the ITRI−IJR 6-month oscillator, relative-strength ratios, and the window-return table.

**Bottom line:** 20-year laggard that outperforms small-caps in short violent bursts (~44% of the
time); currently in a fresh ~2-month-old burst (+28pp over 6M) led by the AMI-meter trio
(ITRI/BMI/Landis) decoupling up while Xylem, SIMS and the broad market fell. Not defensive —
high beta both ways. (No ACES file was in the upload.)
