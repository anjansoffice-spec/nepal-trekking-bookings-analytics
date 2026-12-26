# Nepal Trekking Bookings Analytics

An end-to-end data analysis project on trekking bookings in Nepal, built with **Excel, SQL (SQLite), Python (pandas + matplotlib) and Power BI**. The same business questions were answered in each tool and cross-checked, so every headline number below matches across Excel, SQL, pandas and the Power BI dashboard.

![Power BI dashboard](dashboard.png)

## The problem

A trekking company takes bookings across regions (Everest, Annapurna, Mustang, Manaslu, Langtang) and channels (Instagram, Website Direct, agents and others). This project answers:

- Which regions and channels bring the completed revenue?
- Where do cancellations hurt most?
- When is demand strongest during the year?

## Dataset

- **800 bookings** after cleaning (658 Completed, 80 Cancelled, 62 Pending), 16 columns.
- ⚠️ **This is a synthetic dataset**, created for learning and modelled on a Nepal trekking company. It is not real company data, and the revenue figures are illustrative, not profit.
- Revenue is counted for **Completed bookings only** throughout this project.

## Tools and workflow

1. **Excel** — cleaning (duplicates, TRIM/PROPER, missing values, date formats), SUMIFS/COUNTIFS/AVERAGEIFS, INDEX/MATCH, pivot tables and charts.
2. **SQL (SQLite)** — filtering, GROUP BY aggregation, CASE WHEN rates and seasons, JOINs, CTEs and RANK window functions.
3. **Python (pandas, matplotlib)** — reproducing the Excel/SQL answers in code, bar and line charts.
4. **Power BI** — DAX measures (Total Revenue, Cancellation Rate, Avg Rating, Avg Group Size), KPI cards, bar/line visuals and slicers for region, channel and year.

## Key findings

1. **Everest dominates revenue.** Everest brought NPR 96,471,395 — about **42% of all completed revenue** (NPR 231,457,865) from 216 completed bookings. The next region, Annapurna, brought NPR 47,548,340.
2. **Instagram and Website Direct are neck and neck.** Instagram leads completed revenue with NPR 43,132,035 (109 bookings), only **NPR 113,710 ahead** of Website Direct (NPR 43,018,325, 116 bookings).
3. **Website Direct cancels most; Instagram cancels least.** Cancellation rate = cancelled ÷ all bookings in that channel. Website Direct: 17/140 = **12.14%**. Instagram: 10/134 = **7.46%**. Overall cancellation is 80/800 = **10.0%**.
4. **Autumn is the peak season.** Autumn had 245 completed bookings and NPR 88,523,985 completed revenue; monsoon was weakest with 68 completed bookings and NPR 22,506,890. Monthly completed revenue peaked in **May 2024** at NPR 14,735,580.
5. **Mustang bookings are worth the most each.** Average completed booking value is highest in Mustang (~NPR 524,096) and lowest in Langtang (~NPR 202,642), so Mustang revenue depends on fewer, higher-value bookings. Average group size is 3.50 and average rating is 4.30.

## Recommendations

1. **Protect the Everest product first** — it carries ~42% of revenue, so guide capacity, permits and service quality there matter most; test whether Annapurna can take more demand in peak weeks.
2. **Fix Website Direct cancellations** — at 12.14% it loses the most bookings; clearer deposit/refund terms and reminder messages are the first things to test. Instagram's low cancellation (7.46%) suggests its audience arrives better informed.
3. **Staff and market by season** — push spring/autumn capacity and use monsoon for maintenance, training and early-bird offers instead of discounting peak dates.

## Limitations

- Synthetic data: patterns show how the analysis works, not real market behaviour.
- December 2024 is a partial month (data ends 3 Dec 2024), so its drop on the monthly chart is not a real crash.
- Ratings are missing for 214 of 800 bookings, so the 4.30 average covers rated bookings only.
- Revenue is gross booking value; costs and profit are not in the dataset.

## Files in this repo

- `data/` — raw and cleaned bookings data
- `sql/` — SQL queries (basics, GROUP BY, joins/CTE/RANK)
- `python/` — pandas analysis and charts
- `dashboard.png` — Power BI dashboard screenshot

---

## Tomorrow (Day 11) — upload checklist, not part of the README

Delete everything below this line before uploading. Session A order:

1. Tonight's final dashboard screenshot → save as `dashboard.png`.
2. Create the GitHub repo: name `nepal-trekking-bookings-analytics`, Public, no template README (you will paste this one).
3. Upload: this README (rename to `README.md`), `dashboard.png`, your 3 SQL files, `pandas_analysis.py` + `charts.py`, cleaned Excel file.
4. Open the repo page and check: dashboard image shows, numbers readable, synthetic-data line visible near the top.
5. Send me the repo link — Day 12 resume uses it.

One question for tomorrow morning: do you already have a GitHub account, or do we create one first?
