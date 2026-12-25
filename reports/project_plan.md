# Project plan
## Business problem
A marketplace has orders, customers and products in separate files, with no single view of what drives revenue. InsightIQ combines them.

## 5 business questions
1. How do sales change month by month?
2. Which categories earn the most revenue?
3. Which regions contribute most?
4. How many customers buy more than once?
5. What share of orders is canceled or unavailable?

## KPIs
- Revenue: sum of item price (freight excluded), without canceled/unavailable orders
- Sales: number of items sold
- Orders: unique order_id
- Customers: unique customer_unique_id
- Average order value: revenue / orders
- Repeat customer rate: customers with 2+ orders / all customers

## Timeline
Week 1: plan, setup, data check, prototype. Then: cleaning and EDA, segments, dashboard, forecast.

## Rough Power BI / Tableau layout
    [ Revenue ] [ Orders ] [ Customers ] [ Repeat rate ]
    [ Monthly sales trend                             ]
    [ Top categories          ] [ Region sales        ]
