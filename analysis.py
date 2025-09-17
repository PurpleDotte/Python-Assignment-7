import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import FuncFormatter

# Set seaborn theme for all plots
sns.set_theme(style="whitegrid")

# Define column names
column_names = [
    'Model', 'Year', 'Region', 'Color', 'Fuel_Type', 'Transmission',
    'Engine_Size_L', 'Mileage_KM', 'Price_USD', 'Sales_Volume', 'Sales_Classification'
]

# TASK 1: Load and Clean Data
try:
    # Attempt to load CSV
    df = pd.read_csv('C:\\Users\\Cindy\\Desktop\\Python\\Assignment7\\Python-Assignment-7\\BMW sales data (2010-2024).csv', header=0, names=column_names)
    print("CSV file loaded successfully.\n")
except FileNotFoundError:
    print("Error: File not found. Please check the file path and try again.")
    exit()
except Exception as e:
    print(f"Unexpected error occurred while loading the file: {e}")
    exit()

# Display first 10 rows
print("First 10 rows of data:")
print(df.head(10))

# Data info
print("\nData Information:")
print(df.info())

# Data Cleaning
try:
    # Convert to numeric
    df['Price_USD'] = pd.to_numeric(df['Price_USD'], errors='coerce')
    df['Mileage_KM'] = pd.to_numeric(df['Mileage_KM'], errors='coerce')
    df['Sales_Volume'] = pd.to_numeric(df['Sales_Volume'], errors='coerce')

    # Drop rows with missing values
    df = df.dropna()

    # Convert to string
    df['Year'] = df['Year'].astype(str)
    df['Engine_Size_L'] = df['Engine_Size_L'].astype(str)

    # Drop duplicates
    df = df.drop_duplicates()
    print("\n Data cleaned successfully.\n")
except Exception as e:
    print(f"Error during data cleaning: {e}")
    exit()

# TASK 2: Statistics and Groupings
print("Numerical statistics:\n", df.describe(include='number').round(2))

# Group by Color
color_sales_volume = df.groupby('Color')['Sales_Volume'].mean().round(2)
print("\nAverage sales volume per color:\n", color_sales_volume)
print("Most popular BMW color (highest average sales):", color_sales_volume.idxmax())

# TASK 3: Visualizations

# Convert Year to integer for plotting
df['Year'] = df['Year'].astype(int)

# 1. Line Chart: Sales Volume Over Time
sales_by_year = df.groupby('Year')['Sales_Volume'].sum().reset_index()

plt.figure(figsize=(10, 6))
plt.plot(sales_by_year['Year'], sales_by_year['Sales_Volume'], color='purple', marker='o', linestyle='-')
plt.title("BMW Sales Volume Over Time (2010–2024)", fontsize=14)
plt.xlabel("Year", fontsize=12)
plt.ylabel("Total Sales Volume", fontsize=12)
plt.grid(True)
plt.xticks(sales_by_year['Year'], rotation=45)
plt.tight_layout()
plt.show()

# 2. Bar Chart: Sales by Region
total_sales_per_region = df.groupby('Region')['Sales_Volume'].sum().reset_index()

plt.figure(figsize=(10, 6))
barplot = sns.barplot(data=total_sales_per_region, x='Region', y='Sales_Volume', color='lightgreen')
barplot.set_title("BMW Total Sales Per Region (2010–2024)", fontsize=14)
barplot.set_xlabel("Region", fontsize=12)
barplot.set_ylabel("Total Sales Volume", fontsize=12)
barplot.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f'{int(x):,}'))
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 3. Histogram: Price Distribution
plt.figure(figsize=(10, 6))
sns.histplot(df['Price_USD'], bins=30, kde=True, color='steelblue')
plt.title("Distribution of BMW Prices", fontsize=14)
plt.xlabel("Price (USD)", fontsize=12)
plt.ylabel("Frequency", fontsize=12)
plt.tight_layout()
plt.show()

# 4. Scatter Plot: Price vs. Sales Volume
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='Price_USD', y='Sales_Volume', color='darkorange')
plt.title("Relationship Between Car Price and Sales Volume", fontsize=14)
plt.xlabel("Price (USD)", fontsize=12)
plt.ylabel("Sales Volume", fontsize=12)
plt.grid(True)
plt.tight_layout()
plt.show()
