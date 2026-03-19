import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Data load karo
df = pd.read_csv('../data/city_day.csv')

# Basic info
print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nFirst 5 rows:")
print(df.head())
print("\nMissing values:")
print(df.isnull().sum())

# Data clean karo
df['Date'] = pd.to_datetime(df['Date'])
df.dropna(subset=['AQI'], inplace=True)
print("After cleaning shape:", df.shape)

# City-wise average AQI
city_avg = df.groupby('City')['AQI'].mean().sort_values(ascending=False)
print("\nTop 10 Polluted Cities:")
print(city_avg.head(10))

# Bar chart
plt.figure(figsize=(12,6))
city_avg.head(10).plot(kind='bar', color='red', alpha=0.7)
plt.title('Top 10 Most Polluted Cities in India')
plt.xlabel('City')
plt.ylabel('Average AQI')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('../data/city_aqi.png')
print("\nGraph saved!")

# Monthly AQI trend
df['Month'] = df['Date'].dt.month
monthly_avg = df.groupby('Month')['AQI'].mean()

plt.figure(figsize=(10,5))
plt.plot(monthly_avg.index, monthly_avg.values, marker='o', color='blue', linewidth=2)
plt.title('Monthly Average AQI Trend (All Cities)')
plt.xlabel('Month')
plt.ylabel('Average AQI')
plt.xticks(range(1,13), ['Jan','Feb','Mar','Apr','May','Jun',
                          'Jul','Aug','Sep','Oct','Nov','Dec'])
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('../data/monthly_trend.png')
print("Monthly trend graph saved!")

# AQI Category distribution
category_counts = df['AQI_Bucket'].value_counts()
print("\nAQI Category Distribution:")
print(category_counts)

plt.figure(figsize=(8,8))
plt.pie(category_counts.values, labels=category_counts.index, 
        autopct='%1.1f%%', colors=['green','yellow','orange','red','purple','maroon'])
plt.title('AQI Category Distribution')
plt.tight_layout()
plt.savefig('../data/aqi_distribution.png')
print("Distribution graph saved!")