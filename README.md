**# Advanced Data Analysis and Visualization in Logistics**

This repository contains the code, visualizations, and documentation for Task 3, focusing on Exploratory Data Analysis (EDA) and data visualization techniques to uncover operational bottlenecks and cost drivers in supply chain networks.

**## Project Overview**
The objective of this project is to simulate and analyze a logistics dataset to identify key trends impacting supply chain efficiency. By leveraging Python's data visualization libraries (Matplotlib and Seaborn), the analysis transforms raw shipping records into actionable business insights regarding delivery reliability and transportation expenditures.

**## Dataset Characteristics**
The analysis is built on a simulated dataset of 500 shipping records featuring the following core variables:

* **Distance_km:** Total transit distance (50 - 1200 km).
* **Weight_kg:** Shipment weight (5 - 500 kg).
* **Transport_Cost_USD:** Calculated cost factoring in distance, weight, and random fuel/toll variance.
* **Delivery_Time_Days:** Transit duration based on distance plus random delays.
* **Route:** Categorical geographic corridors (North, South, East, West).

**## Key Visualizations & Insights**

1. **Delivery Time Distribution (Histogram with KDE):** Reveals a right-skewed distribution where the majority of deliveries take 2-6 days, but a pronounced long tail extends beyond 8 days. These outliers represent critical SLA (Service Level Agreement) risks.
2. **Cost Drivers (Scatter Plot):** Maps cost against distance segmented by route. Visually confirms that specific geographic corridors experience highly inflated costs relative to their transit length, highlighting areas for immediate carrier renegotiation.
3. **Correlation Heatmap:** Quantifies linear relationships, proving a near-perfect correlation (0.95+) between distance and transport cost, while demonstrating that package weight has a surprisingly minimal impact (~0.20) on overall pricing in this specific network model.

**## Repository Contents**

* `logistics_eda.py`: The core Python script used to simulate the dataset and generate the Matplotlib/Seaborn visualizations.
* `Week3_Advanced_Logistics_EDA.docx`: The comprehensive analytical report detailing the methodology, visualizations, and strategic business recommendations.

**## Dependencies**
Ensure you have the following Python libraries installed:

```bash

pip install pandas numpy matplotlib seaborn

```

**## How to Run**
Execute the script via your terminal to automatically generate the simulated dataset and view the interactive visualizations:

```bash

python logistics_eda.py

```
