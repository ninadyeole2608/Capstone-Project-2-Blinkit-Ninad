
# Blinkit Delivery SLA Diagnostic Dashboard

## Dashboard Objective
Monitor 10-minute delivery SLA compliance across Bengaluru and Mumbai, identify bottlenecks and support operational decisions.

## KPI Cards
- Total delivered orders: 19,772
- SLA compliance: 84.26%
- Late orders: 3,113
- Average delivery time: 7.68 minutes
- Target SLA: 90%

## C1 - Worksheets

### Worksheet 1: City-wise SLA Compliance
- Question answered: Which city has better SLA compliance?
- Chart type: Bar chart
- Columns shelf: City
- Rows shelf: SLA Compliance (%)
- Marks colour: City
- Filters: City, Week, Day-part, Category
- Values: Bengaluru 84.92%, Mumbai 83.60%

### Worksheet 2: Weekly SLA Trend
- Question answered: Is SLA compliance improving or declining?
- Chart type: Line chart
- Columns shelf: Project Week
- Rows shelf: SLA Compliance (%)
- Marks colour: City
- Filters: City, Week, Day-part, Category
- Values: Week 1 86.51%, Week 2 85.52%, Week 3 83.73%, Week 4 81.26%

### Worksheet 3: Day-part Performance
- Question answered: Which time period has the weakest SLA?
- Chart type: Bar chart
- Columns shelf: Day-part
- Rows shelf: SLA Compliance (%)
- Marks colour: SLA Compliance
- Filters: City, Week, Day-part, Category
- Values: Evening 70.26%, Morning 92.19%, Midday 92.62%, Afternoon 92.83%, Night 92.89%

### Worksheet 4: Cluster Bottlenecks
- Question answered: Which clusters contribute most to excess late orders?
- Chart type: Horizontal bar chart
- Columns shelf: Excess Late Orders
- Rows shelf: City and Cluster
- Marks colour: SLA Compliance
- Filters: City, Week, Day-part, Category
- Values: Bengaluru–Whitefield 242.85 excess late orders; Mumbai–Lower Parel 420 late orders.

### Worksheet 5: Category Performance
- Question answered: Which product categories have weaker SLA performance in each city?
- Chart type: Heatmap
- Columns shelf: Category
- Rows shelf: City
- Marks colour: SLA Compliance
- Filters: City, Week, Day-part, Category
- Values: Mumbai Fruits & Vegetables 74.34%; Bengaluru Ice Cream & Frozen 81.89%.

## C2 - Filters and Parameters

- City filter: Applies to all five worksheets.
- Week filter: Applies to all five worksheets.
- Day-part filter: Applies to all five worksheets.
- Category filter: Applies to all five worksheets.
- Top-N parameter: Integer, default 5, minimum 3, maximum 8.
- Ranking measure: Excess late orders, descending.
- Top-N parameter applies only to the Cluster Bottlenecks worksheet.

## C3 - Dashboard Layout

1. Top: Dashboard title and KPI cards. This gives viewers an immediate performance summary.
2. Middle left: City-wise SLA comparison. This highlights the difference between cities.
3. Middle right: Weekly SLA trend. This shows whether performance is improving or declining.
4. Bottom left: Day-part performance. This makes the evening bottleneck visible.
5. Bottom middle: Cluster bottlenecks. This helps identify priority clusters.
6. Bottom right: Category performance heatmap. This shows city-category differences.

Keep the filters in a visible side panel.

## Annotations
- Reference line at 90% SLA target.
- Highlight Evening compliance at 70.26%.
- Highlight Bengaluru–Whitefield and Mumbai–Fruits & Vegetables as priority investigation areas.

## Refresh Recommendation
Refresh daily after delivery records are finalized.
