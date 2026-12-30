
# Blinkit - Quick-Commerce Delivery SLA Diagnostic

## Project Overview

This project analyses a synthetic quick-commerce delivery dataset for Bengaluru and Mumbai over 2–29 November 2026.

The objective is to evaluate the 10-minute delivery promise, identify weak-performing segments and recommend areas for operational investigation.

**Dataset:** Synthetic data generated using the supplied `make_data.py` script.

**SLA definition:** An order is on time when `delivery_minutes <= 10`.

**SLA target:** 90%.

---

# A. Data Preparation and KPI Foundation

## A1. Data Cleaning

The raw dataset contained 20,702 rows.

Cleaning steps performed:

1. Removed 240 exact duplicate records to prevent repeated orders from inflating the analysis.
2. Removed 30 test-customer records where `customer_id = test_01` to exclude artificial test data.
3. Removed the raw city column and merged the authoritative city and cluster mapping from `dark_stores.csv`.

### Data reconciliation output

| Metric | Count |
|---|---:|
| Raw rows | 20,702 |
| Duplicates removed | 240 |
| Test records removed | 30 |
| Clean rows | 20,432 |
| Cancelled orders | 660 |
| Delivered orders | 19,772 |

If duplicates were retained, order volumes and performance metrics could be overstated. If test records were retained, artificial orders could distort the results. If the store mapping was not used, inconsistent city names and incorrect cluster attribution could affect comparisons.

The cleaned dataset was saved as `orders_clean.csv`.

## A2. SLA KPI Definition

### KPI: SLA Compliance

**Definition:** Percentage of delivered orders completed within 10 minutes.

Formula:

SLA Compliance = (On-time delivered orders / Total delivered orders) × 100

Only delivered orders are included in the denominator. Cancelled orders are excluded.

| Metric | Result |
|---|---:|
| Delivered orders | 19,772 |
| On-time orders (<=10 minutes) | 16,659 |
| Late orders (>10 minutes) | 3,113 |
| SLA compliance | 84.26% |
| Target | 90% |

The calculation uses `<= 10` because an order delivered in exactly 10 minutes meets the promise. Using `< 10` would exclude 173 orders delivered in exactly 10 minutes and reduce compliance to 83.38%.

### KPI Card Specification

- Name: SLA Compliance
- Business question: What percentage of delivered orders met the 10-minute promise?
- Formula: On-time delivered orders / Total delivered orders × 100
- Starting value: 84.26%
- Target: 90%
- Owner: Regional Operations Director
- Source: `orders_clean.csv`
- Dimensions: City, week, day-part, cluster and category.

## A3. SQL and Pandas Baseline Analysis

SQL and Pandas were used to calculate and cross-check overall and city-wise SLA compliance.

### Overall results

| Delivered orders | On-time orders | SLA compliance |
|---:|---:|---:|
| 19,772 | 16,659 | 84.26% |

### City-wise results

| City | Total orders | On-time orders | SLA compliance |
|---|---:|---:|---:|
| Bengaluru | 9,825 | 8,343 | 84.92% |
| Mumbai | 9,947 | 8,316 | 83.60% |

### Weekly results

| Project week | Calendar week | Total orders | On-time orders | Compliance |
|---|---:|---:|---:|---:|
| Week 1 | 44 | 4,936 | 4,270 | 86.51% |
| Week 2 | 45 | 4,960 | 4,242 | 85.52% |
| Week 3 | 46 | 4,935 | 4,132 | 83.73% |
| Week 4 | 47 | 4,941 | 4,015 | 81.26% |

Compliance declined by 5.25 percentage points from Week 1 to Week 4.

**Verification:** SQL and Pandas produced matching overall and city-wise compliance results.

SQL files are available in the `sql/` folder.

## A4. Stakeholder Analysis

| Stakeholder | Interest | Influence | Engagement strategy |
|---|---|---|---|
| Regional Operations Director | High | High | Manage closely |
| City Operations Heads | High | High | Manage closely |
| Dark-store Managers | High | Medium | Keep informed |
| Finance | Medium | High | Keep satisfied |
| Data Team | High | Medium | Keep informed |

**Primary stakeholder question:** Why is 10-minute delivery compliance falling in Bengaluru and Mumbai?

**Information required:** Reliable delivery performance data by city, time, cluster and category.

**Proposed output:** A regional SLA dashboard and bottleneck analysis.

The Regional Operations Director needs to review SLA compliance and delivery bottlenecks weekly so that corrective operational decisions can be taken on time.

---

# B. Diagnostic Analysis

## B1. Delivery Performance by Day-part

| Day-part | Total orders | Late orders | SLA compliance |
|---|---:|---:|---:|
| Morning | 3,509 | 274 | 92.19% |
| Midday | 3,253 | 240 | 92.62% |
| Afternoon | 3,739 | 268 | 92.83% |
| Evening | 7,387 | 2,197 | 70.26% |
| Night | 1,884 | 134 | 92.89% |

**Finding:** Evening is the weakest period, with compliance of only 70.26%. All other day-parts have compliance above 92%.

Evening should therefore be the first priority for further investigation.

## B2. Cluster Performance

### Bengaluru

| Cluster | Total orders | Late orders | Compliance | Rank |
|---|---:|---:|---:|---:|
| Whitefield | 2,478 | 633 | 74.46% | 1 |
| Koramangala | 2,473 | 289 | 88.31% | 2 |
| Indiranagar | 2,399 | 276 | 88.50% | 3 |
| HSR Layout | 2,475 | 284 | 88.53% | 4 |

### Mumbai

| Cluster | Total orders | Late orders | Compliance | Rank |
|---|---:|---:|---:|---:|
| Lower Parel | 2,534 | 420 | 83.43% | 1 |
| Andheri West | 2,466 | 404 | 83.62% | 2 |
| Powai | 2,460 | 402 | 83.66% | 3 |
| Bandra | 2,487 | 405 | 83.72% | 4 |

**Finding:** Bengaluru–Whitefield is a clear weak-performing cluster at 74.46%. Mumbai's cluster compliance rates are relatively close, ranging from 83.43% to 83.72%.

The ranking identifies relative performance, not the actual causes of delays.

## B3. Category Performance

### Overall category results

| Category | Total orders | On-time orders | Compliance |
|---|---:|---:|---:|
| Fruits & Vegetables | 3,874 | 3,102 | 80.07% |
| Ice Cream & Frozen | 2,387 | 1,983 | 83.07% |
| Personal Care & Household | 1,877 | 1,592 | 84.82% |
| Grocery & Staples | 5,429 | 4,645 | 85.56% |
| Dairy & Bakery | 2,912 | 2,503 | 85.95% |
| Snacks & Beverages | 3,293 | 2,834 | 86.06% |

### City and category comparison

- Mumbai Fruits & Vegetables: 74.34% compliance.
- Bengaluru Fruits & Vegetables: 85.99% compliance.
- Bengaluru Ice Cream & Frozen: 81.89% compliance.
- Mumbai Ice Cream & Frozen: 84.23% compliance.

### Evening comparison

| Category | Evening compliance | Outside Evening compliance |
|---|---:|---:|
| Fruits & Vegetables | 61.35% | 88.77% |
| Ice Cream & Frozen | 72.34% | 93.67% |

**Finding:** Fruits & Vegetables performs particularly poorly in Mumbai, while Ice Cream & Frozen performs worse in Bengaluru than in Mumbai. Both categories show weaker performance during Evening hours.

## B4. Top Three Bottleneck Patterns

Excess late orders were calculated as:

Excess late orders = Actual late orders − (Segment orders × Overall late rate)

Overall late rate = 15.74%.

| Rank | Segment | Orders | Compliance | Excess late orders |
|---|---|---:|---:|---:|
| 1 | Evening | 7,387 | 70.26% | 1,033.95 |
| 2 | Bengaluru – Whitefield | 2,478 | 74.46% | 242.85 |
| 3 | Mumbai – Fruits & Vegetables | 1,968 | 74.34% | 195.15 |

The three largest bottlenecks are Evening, Bengaluru–Whitefield, and Mumbai–Fruits & Vegetables. Evening has the highest excess late orders and the lowest compliance. These segments should be prioritized for further operational investigation.

These are observed performance patterns, not proven operational causes.

## B5. Confidence Interval Analysis

Approximate 95% confidence intervals were calculated for differences in average delivery time.

| Comparison | Segment n | Comparison n | Mean gap (minutes) | 95% CI |
|---|---:|---:|---:|---|
| Evening vs other day-parts | 7,387 | 12,385 | +2.08 | [2.00, 2.15] |
| Whitefield vs other clusters | 2,478 | 17,294 | +1.34 | [1.23, 1.45] |
| Mumbai F&V vs other Mumbai categories | 1,968 | 7,979 | +1.33 | [1.20, 1.45] |
| Ice Cream vs Grocery – all hours | 2,387 | 5,429 | +0.23 | [0.10, 0.36] |
| Ice Cream vs Grocery – outside Evening | 1,201 | 3,441 | -0.11 | [-0.25, 0.02] |

The first four intervals do not include zero, indicating a statistically clear difference under this approximate interval method. The final interval includes zero, so there is no statistically clear difference between Ice Cream and Grocery outside Evening.

---

# C. Dashboard Design

The dashboard specification is documented in:

`dashboard_spec.md`

It includes:

- KPI cards and dashboard objective.
- Five worksheets and their chart configurations.
- Filters and Top-N parameter.
- Dashboard placement and annotations.
- Daily refresh recommendation.

The dashboard is designed to monitor the 90% target and make weak-performing segments visible to operations stakeholders.

---

# D. AI Prompt, Claim Audit and Pipeline

## D1. Structured Analysis Prompt

### Task
Analyse the synthetic quick-commerce delivery dataset, clean it and calculate 10-minute SLA compliance.

### Context
The dataset covers Bengaluru and Mumbai from 2–29 November 2026. Relevant columns include order_id, customer_id, store_id, city, order_ts, category, items, order_value_inr, distance_km, delivery_minutes and status. Status values are delivered and cancelled. An order is on time when delivery_minutes <= 10.

### Constraints
Use only the supplied columns. Use Python code for calculations. Remove exact duplicates and test-customer records. Exclude cancelled orders from SLA calculations. Do not assume causes when supporting fields are unavailable. Clearly state any assumptions and metrics that cannot be calculated.

### Format
Report row counts, date range, column profile, data-quality issues and three headline findings with supporting calculations. Organize the results by city, week, day-part, cluster and category. List follow-up questions for the operations owner.

## D2. Claim Audit

The following claims were checked against the available synthetic dataset.

| No. | Claim | Audit finding |
|---|---|---|
| 1 | The file contains 20,702 orders. | There are 20,702 raw rows but only 20,462 unique order IDs because 240 rows are exact duplicates. |
| 2 | Mumbai has 3,380 delivered orders. | Incorrect. Mumbai has 9,947 delivered orders. |
| 3 | Average customer satisfaction is 4.2/5. | Cannot be verified. No customer satisfaction column exists. |
| 4 | Average delivery is 7.7 minutes, so almost every order meets the promise. | Average is 7.68 minutes, but only 84.26% meet the SLA. The average does not establish that almost every order is on time. |
| 5 | Fastest delivery was 1 minute. | Incorrect. Minimum recorded delivery time is 2.6 minutes. |
| 6 | Compliance fell from 86.5% to 81.3%, a 12-point drop. | Incorrect. The drop is 5.25 percentage points, from 86.51% to 81.26%. |
| 7 | Late deliveries were caused by rider shortages. | Unsupported. No rider or staffing information is available. |
| 8 | Delays are increasing everywhere and the worst cluster should be closed. | Unsupported. Evening is the clear weak period, but other day-parts exceed 92% compliance. The data does not establish that a cluster should be closed. |

### Important proof values

- Raw rows: 20,702.
- Unique order IDs: 20,462.
- Mumbai delivered orders: 9,947.
- Average delivery time: 7.68 minutes.
- Minimum delivery time: 2.6 minutes.
- SLA compliance: 84.26%.
- Weekly compliance decline: 5.25 percentage points.
- Rider/staffing fields: None.

## D3. Reusable Python Pipeline

The reusable pipeline is saved as `pipeline.py`.

It contains three main functions:

1. `clean(raw, stores)` removes duplicates and test records, then applies the store mapping.
2. `check(raw, cleaned)` prints the data reconciliation.
3. `summarize(cleaned)` calculates overall, city-wise and worst-cluster compliance.

The pipeline reads the raw dataset and store mapping, creates `orders_clean.csv`, and prints the results.

### Pipeline output

```text
Raw rows: 20702
Exact duplicates removed: 240
Test records removed: 30
Clean rows: 20432
Cancelled orders: 660
Delivered orders: 19772

OVERALL SLA COMPLIANCE
84.26%

CITY-WISE SLA COMPLIANCE
Bengaluru: 84.92%
Mumbai: 83.60%

WORST-PERFORMING CLUSTER
Bengaluru - Whitefield: 74.46%
