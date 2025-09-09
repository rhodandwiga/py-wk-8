# Task 1: Load and Explore the Dataset
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset with error handling
try:
    df = pd.read_csv("C:/Users/dell7470/Desktop/weather.csv", parse_dates=["Date"])

    print("Dataset loaded successfully!")
except FileNotFoundError:
    print("Error: The file was not found. Please check the filename.")
except Exception as e:
    print("An error occurred:", e)

# Show first few rows
print("\nFirst 5 rows:")
print(df.head())

# Explore structure
print("\nDataset Info:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Clean dataset (drop rows with missing values, if any)
df = df.dropna()

# -------------------------------------------------
# Task 2: Basic Data Analysis
print("\nBasic Statistics:")
print(df.describe())

# Group by City and compute mean Temperature
city_mean_temp = df.groupby("City")["Temperature"].mean()
print("\nAverage Temperature per City:")
print(city_mean_temp)

# Interesting Finding Example:
# If Nairobi is cooler than Mombasa on average
if city_mean_temp["Nairobi"] < city_mean_temp["Mombasa"]:
    print("\nFinding: Mombasa is generally hotter than Nairobi.")

# -------------------------------------------------
# Task 3: Data Visualization

# 1. Line Chart - Temperature trend over time
plt.figure(figsize=(8,5))
for city in df["City"].unique():
    subset = df[df["City"] == city]
    plt.plot(subset["Date"], subset["Temperature"], label=city)
plt.title("Temperature Trend Over Time")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.legend()
plt.show()

# 2. Bar Chart - Average humidity per city
city_mean_humidity = df.groupby("City")["Humidity"].mean()
city_mean_humidity.plot(kind="bar", color=["skyblue","orange"])
plt.title("Average Humidity by City")
plt.xlabel("City")
plt.ylabel("Humidity (%)")
plt.show()

# 3. Histogram - Rainfall distribution
df["Rainfall"].hist(bins=5, edgecolor="black")
plt.title("Rainfall Distribution")
plt.xlabel("Rainfall (mm)")
plt.ylabel("Frequency")
plt.show()

# 4. Scatter Plot - Temperature vs Humidity
plt.scatter(df["Temperature"], df["Humidity"], c="green", alpha=0.6)
plt.title("Temperature vs Humidity")
plt.xlabel("Temperature (°C)")
plt.ylabel("Humidity (%)")
plt.show()
