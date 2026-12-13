# Electric Vehicle Market Performance & Insights

An interactive Tableau project that analyses the global electric vehicle (EV) market, with the dashboards embedded in a Flask website.

**Author:** Vaidehi Maltare

## Problem Statement

The EV industry is growing fast. Manufacturers, analysts and policymakers need to know which vehicle categories sell the most, which manufacturers lead, which battery technologies dominate, and how range, price and customer rating compare across categories.

## Dataset

`ev_market_train` - EV market data with manufacturer, category, battery type, battery capacity, driving range, price, customer rating, manufacturing country, market region and annual sales units.

## What Was Built

- **9 visualizations:** Top 10 Manufacturers, Sales By Country (map), Battery Type Share, Sales By Category, Average Range, Customer Rating, Price vs Range, Sales By Region, Range Efficiency
- **2 dashboards:** EV Market Performance and EV Insights
- **1 story** with 5 scenes: EV Market Overview, EV Insights, Manufacturing Countries, Battery Technology, Leading Manufacturers
- **Filters:** Category, Manufacturing Country, Battery Type, Market Region
- **Calculated field:** Range per kWh (average range divided by average battery capacity)
- **Responsive design:** phone layout for the EV Market Performance dashboard
- **Web integration:** dashboards and story embedded in a Flask website (`app.py`)

## Key Insights

- Two-Wheeler Scooters have the highest sales, followed by Hatchbacks and Compact SUVs.
- AmpereWorks is the top manufacturer by annual sales.
- NMC and LFP batteries have the largest market share.
- India and China lead in sales by manufacturing country.
- Luxury Sedans have the longest average driving range (about 550 km).
- Customer ratings are close to 4 out of 5 in every category.

## Links

- **Tableau Public:** https://public.tableau.com/app/profile/vaidehi.maltare8445/viz/e_v/EVInsights
- **Demo video:** https://drive.google.com/file/d/1iJydij2xqQyMHJD-OhK_eX0AP8yrLkKy/view?usp=drive_link

## How to Run the Flask Website

1. Install Python 3 and Flask: `py -m pip install flask`
2. Run: `py app.py`
3. Open `http://127.0.0.1:5000` in a browser.

## Tools Used

Tableau Public, Python, Flask, HTML/CSS
