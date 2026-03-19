import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.preprocessing import LabelEncoder
import joblib

# Data load karo
df = pd.read_csv('../data/city_day.csv')
df['Date'] = pd.to_datetime(df['Date'])
df.dropna(subset=['AQI'], inplace=True)

# Features banao
df['month'] = df['Date'].dt.month
df['day_of_week'] = df['Date'].dt.dayofweek
df['year'] = df['Date'].dt.year

# Lag feature — previous day AQI
df = df.sort_values(['City', 'Date'])
df['prev_AQI'] = df.groupby('City')['AQI'].shift(1)
df.dropna(subset=['prev_AQI'], inplace=True)

# City encode karo
le = LabelEncoder()
df['City_enc'] = le.fit_transform(df['City'])

# Features aur target
features = ['City_enc', 'month', 'day_of_week', 'year', 'prev_AQI']
X = df[features]
y = df['AQI']

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

# Model train karo
print("Model training ho raha hai...")
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Accuracy check karo
preds = model.predict(X_test)
mae = mean_absolute_error(y_test, preds)
r2 = r2_score(y_test, preds)
print(f"MAE: {mae:.2f}")
print(f"R² Score: {r2:.3f}")

# Model save karo
joblib.dump(model, 'model.pkl')
joblib.dump(le, 'label_encoder.pkl')
print("Model saved!")
print("Cities:", list(le.classes_))