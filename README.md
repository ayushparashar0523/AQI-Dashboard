# 🌫️ India Air Quality Index (AQI) Dashboard

A Machine Learning powered dashboard to predict and visualize 
Air Quality Index across Indian cities.

## 🚀 Live Demo
![Dashboard](data/city_aqi.png)

## 📌 Features
- Predict next-day AQI for 26 Indian cities
- Interactive Folium map with color-coded AQI circles
- Top 10 most polluted cities bar chart
- Monthly AQI trend analysis
- Real-time prediction via Flask REST API

## 🛠️ Tech Stack
| Component | Technology |
|-----------|-----------|
| Frontend | Streamlit + Folium + Plotly |
| Backend | Flask REST API |
| ML Model | Random Forest Regressor |
| Dataset | Kaggle - India AQI (2015-2020) |

## 📊 Model Performance
- R² Score: 0.756
- MAE: 33.26 AQI units

## ⚙️ How to Run

### 1. Clone the repo
```bash
git clone https://github.com/ayushparashar0523/AQI-Dashboard.git
cd AQI-Dashboard
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Train the model
```bash
cd backend
python3 model.py
```

### 4. Start Flask API
```bash
python3 app.py
```

### 5. Start Streamlit
```bash
cd ../frontend
streamlit run app.py
```

## 👨‍💻 Made by
**Ayush Parashar** | B.Tech AI & DS