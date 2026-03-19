import streamlit as st
import requests
import folium
from streamlit_folium import st_folium
import pandas as pd
import plotly.express as px
import datetime

st.set_page_config(page_title="India AQI Dashboard", layout="wide")
st.title("🌫️ India Air Quality Index Dashboard")

# City coordinates
CITY_COORDS = {
    "Ahmedabad": (23.02, 72.57), "Aizawl": (23.72, 92.71),
    "Amaravati": (16.51, 80.51), "Amritsar": (31.63, 74.87),
    "Bengaluru": (12.97, 77.59), "Bhopal": (23.25, 77.40),
    "Chandigarh": (30.73, 76.77), "Chennai": (13.08, 80.27),
    "Delhi": (28.61, 77.20), "Gurugram": (28.45, 77.02),
    "Guwahati": (26.14, 91.74), "Hyderabad": (17.38, 78.48),
    "Jaipur": (26.91, 75.78), "Kochi": (9.93, 76.26),
    "Kolkata": (22.57, 88.36), "Lucknow": (26.84, 80.94),
    "Mumbai": (19.07, 72.87), "Patna": (25.59, 85.13),
    "Visakhapatnam": (17.68, 83.21)
}

# AQI color function
def aqi_color(aqi):
    if aqi <= 50: return 'green'
    elif aqi <= 100: return 'lightgreen'
    elif aqi <= 200: return 'orange'
    elif aqi <= 300: return 'red'
    elif aqi <= 400: return 'darkred'
    else: return 'purple'

# Sidebar
with st.sidebar:
    st.header("🔮 AQI Predictor")
    city = st.selectbox("City chuno", list(CITY_COORDS.keys()))
    prev_aqi = st.slider("Tomorrow AQI", 0, 500, 150)
    now = datetime.datetime.now()

    if st.button("Predict AQI", type="primary"):
        try:
            res = requests.post("http://127.0.0.1:5000/predict", json={
                "city": city,
                "month": now.month,
                "day_of_week": now.weekday(),
                "year": now.year,
                "prev_aqi": prev_aqi
            }).json()

            aqi = res['aqi']
            cat = res['category']

            st.metric("Predicted AQI", aqi)
            color_map = {
                'Good': '🟢', 'Satisfactory': '🟡',
                'Moderate': '🟠', 'Poor': '🔴',
                'Very Poor': '🟣', 'Severe': '⚫'
            }
            st.markdown(f"### {color_map.get(cat, '⚪')} {cat}")

        except:
            st.error("Flask server chal raha hai? backend/app.py check karo!")

# Main area — 2 columns
col1, col2 = st.columns([3, 2])

with col1:
    st.subheader("🗺️ India AQI Map")
    df = pd.read_csv('../data/city_day.csv')
    df.dropna(subset=['AQI'], inplace=True)
    city_avg = df.groupby('City')['AQI'].mean()

    m = folium.Map(location=[22, 80], zoom_start=5)
    for city_name, (lat, lon) in CITY_COORDS.items():
        aqi_val = city_avg.get(city_name, 150)
        folium.CircleMarker(
            [lat, lon],
            radius=aqi_val/15,
            color=aqi_color(aqi_val),
            fill=True,
            fill_opacity=0.7,
            popup=f"{city_name}: {aqi_val:.0f} AQI"
        ).add_to(m)
    st_folium(m, width=600, height=400)

with col2:
    st.subheader("📊 Top 10 Polluted Cities")
    top10 = city_avg.sort_values(ascending=False).head(10)
    fig = px.bar(
        x=top10.values,
        y=top10.index,
        orientation='h',
        color=top10.values,
        color_continuous_scale='Reds',
        labels={'x': 'Average AQI', 'y': 'City'}
    )
    fig.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig, use_container_width=True)

# Monthly trend
st.subheader("📈 Monthly AQI Trend")
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.month
monthly = df.groupby('Month')['AQI'].mean().reset_index()
monthly['Month_Name'] = ['Jan','Feb','Mar','Apr','May','Jun',
                          'Jul','Aug','Sep','Oct','Nov','Dec']
fig2 = px.line(monthly, x='Month_Name', y='AQI',
               markers=True, title='Average AQI by Month')
st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")
st.markdown("### Made by Ayush Parashar")