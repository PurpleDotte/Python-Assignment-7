# BMW Sales Data Analysis (2010–2024)

## Overview

This project focuses on analyzing BMW car sales data from 2010 to 2024 using Python. The analysis covers key factors like region, price, color, and year. It also includes multiple types of data visualizations to better understand the trends and insights.

---

## Files Included

- `BMW sales data (2010-2024).csv` – The dataset containing BMW sales information.
- `analysis.py` – The Python script for data analysis, cleaning, and visualization.
- `README.md` – This file.

---

## Objectives

- Load and clean the dataset with proper error handling.
- Perform exploratory data analysis (EDA).
- Visualize sales trends using customized plots.
- Identify patterns based on regions, pricing, and other features.

---

## 🛠️ Technologies Used

- **Python 3.x**
- `pandas` – for data manipulation
- `numpy` – for numerical operations
- `matplotlib` – for plotting and customization
- `seaborn` – for enhanced data visualizations

---

## 🔍 Analysis Steps

### 1. **Data Loading & Error Handling**
- Used `try/except` to catch common errors (like missing file or wrong data types).
- Checked for null values and removed incomplete records.
- Converted columns like `Price_USD` and `Mileage_KM` to numeric types safely.
- Dropped duplicate rows.

### 2. **Statistical Summary**
- Displayed key descriptive statistics (mean, std, etc.).
- Grouped data by color and calculated the average sales volume.
- Found that **"Silver"** is the most popular color based on sales volume.

### 3. **Visualizations**
All plots were customized using **Matplotlib** and **Seaborn**:
  
#### Line Chart: Sales Volume Over Time
- Shows total sales volume from 2010 to 2024.
- Used markers and labels for clarity.

#### Bar Chart: Sales by Region
- Highlights total sales volume for each region.
- Includes formatted y-axis with commas.

#### Histogram: Price Distribution
- Shows how car prices are distributed.
- Includes KDE (smooth curve) to show the density.

#### Scatter Plot: Price vs Sales Volume
- Explores relationship between price and how well the car sells.

---

## Plot Customization Features

- All plots include **titles**, **axis labels**, **gridlines**, and **rotation** for readability.
- Used `seaborn.set_theme()` to apply a consistent visual style.
- Applied formatted axis ticks for better readability (e.g., comma separators for large numbers).

---

## How to Run the Project

1. Make sure Python 3.x is installed.
2. Install required libraries using pip:

pip install pandas numpy matplotlib seaborn

3. Place the CSV file in the same folder as analysis.py.
4. Run the script.

python analysis.py

---

## Sample Insights

- Sales volume fluctuated year by year with some clear trends.
- Certain regions performed much better in total sales.
- Car colour influences sales, silver cars were the top choice.
- Price and sales volume have a visible trend,  but it's not a straight line (non-linear relationship).

---

## Handling Error Notes

- Missing file: displays a message and stops execution.
- Wrong data types: Tries to convert and skips problematic entries.
- Missing data: Drops rows with missing key fields (like price or volume).
- Duplicate rows: Automatically removed.
