# Data dictionary

All dashboards share the calendar and scenario columns; measures differ per dashboard. Grain: one row per Month × dashboard dimension.

| Column | Type | Description |
|---|---|---|
| Date | date | Month start (join to DimDate) |
| Year / Month / Month Name / Quarter | int/text | Calendar attributes |
| Scenario | text | Actual (extend with Budget/Forecast rows in production) |

## Executive Financial Performance
- Dimension: **Business Unit** — Consumer Health, Pharma, Nutrition, Diagnostics, Corporate
- Measures: Revenue, Gross Profit, EBITDA, Operating Cash Flow

## Budget vs Actual Analysis
- Dimension: **P&L Line** — Revenue, COGS, Gross Profit, SG&A, R&D, EBITDA
- Measures: Actual, Budget, Forecast

## Rolling Forecast & Forecast Accuracy
- Dimension: **Forecast Vintage** — Jan Outlook, Mar Outlook, Jun Outlook, Sep Outlook, Nov Outlook
- Measures: Forecast Revenue, Actual Revenue, Forecast EBITDA

## Long-Range Strategic Financial Planning
- Dimension: **Scenario** — Base Case, Growth Case, Downside, Transformation, M&A Case
- Measures: Revenue, EBITDA, Capex, Free Cash Flow

## OPEX and Cost Centre Controlling
- Dimension: **Cost Centre** — Finance, HR, IT, Supply Chain, Commercial, R&D Operations
- Measures: OPEX Actual, OPEX Budget, Headcount Cost

## Profit & Loss Deep-Dive Analytics
- Dimension: **P&L Line** — Revenue, COGS, Gross Profit, SG&A, R&D, D&A, EBIT, Net Income
- Measures: Actual, Prior Year, Budget

## Cost of Goods Manufactured (COGM)
- Dimension: **Plant** — Hyderabad Plant, Pune Plant, Goa Plant, Baddi Plant
- Measures: Material Cost, Labour Cost, Overhead Cost, Units Produced

## Manufacturing Variance Analysis
- Dimension: **Variance Type** — Material Price, Material Usage, Labour Efficiency, Yield Loss, Overhead Absorption
- Measures: Variance Amount, Standard Cost, Actual Cost

## Plant Productivity & Operational Efficiency
- Dimension: **Production Line** — Line A, Line B, Line C, Packaging, Utilities
- Measures: Output Units, Planned Units, Downtime Hours, Energy kWh

## Procurement & Supplier Analytics
- Dimension: **Category** — Raw Materials, Packaging, Logistics, IT Services, MRO, Professional Services
- Measures: Spend, Savings, Purchase Orders

## Inventory and Working Capital
- Dimension: **Inventory Class** — Raw Material, Work in Progress, Finished Goods, Spare Parts
- Measures: Inventory Value, Receivables, Payables, COGS

## Revenue Growth & Sales Performance
- Dimension: **Sales Region** — North, South, East, West, Central, Exports
- Measures: Revenue, Units Sold, New Customers

## Price-Volume-Mix Analysis
- Dimension: **Product Family** — Core Brands, Premium, Value, New Launches, Discontinued
- Measures: Revenue, Units, Average Price

## Customer and Product Profitability
- Dimension: **Customer Segment** — Key Accounts, Distributors, Modern Trade, E-Commerce, Institutional
- Measures: Revenue, Gross Profit, Cost to Serve

## Regional and Country Performance
- Dimension: **Country** — India, UAE, Saudi Arabia, Singapore, Australia, United Kingdom
- Measures: Revenue (USD m), EBITDA (USD m), FX Impact

## Commercial Forecasting
- Dimension: **Channel** — General Trade, Modern Trade, E-Commerce, Pharmacy, Institutional
- Measures: Forecast Revenue, Actual Revenue, Pipeline Value

## Workforce and Headcount Planning
- Dimension: **Function** — Finance, Commercial, Manufacturing, R&D, Digital & IT, HR
- Measures: Headcount, Payroll Cost, Open Roles, Attrition

## Cash Flow and Liquidity Analytics
- Dimension: **Cash Flow Category** — Operating, Investing, Financing, Working Capital, Capex
- Measures: Cash Inflow, Cash Outflow, Closing Cash

## Enterprise KPI and Performance Scorecard
- Dimension: **KPI Pillar** — Financial, Customer, Operations, People, Sustainability
- Measures: KPI Score, Target Score, Prior Score

## Strategy Execution and Management Reporting
- Dimension: **Strategic Initiative** — Digital Finance, Cost Transformation, Growth Platforms, Supply Resilience, ESG Programme
- Measures: Benefits Realised, Benefits Target, Milestones Complete, Investment
