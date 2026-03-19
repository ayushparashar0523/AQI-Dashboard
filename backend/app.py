from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np

app = Flask(__name__)
CORS(app)

# Models load karo
model = joblib.load('model.pkl')
le = joblib.load('label_encoder.pkl')

# AQI Category function
def get_category(aqi):
    if aqi <= 50: return 'Good'
    elif aqi <= 100: return 'Satisfactory'
    elif aqi <= 200: return 'Moderate'
    elif aqi <= 300: return 'Poor'
    elif aqi <= 400: return 'Very Poor'
    else: return 'Severe'

# Cities list endpoint
@app.route('/cities', methods=['GET'])
def cities():
    return jsonify({'cities': list(le.classes_)})

# Prediction endpoint
@app.route('/predict', methods=['POST'])
def predict():
    d = request.json
    city_enc = le.transform([d['city']])[0]
    X = np.array([[city_enc, d['month'], 
                   d['day_of_week'], d['year'], d['prev_aqi']]])
    pred = float(model.predict(X)[0])
    return jsonify({
        'aqi': round(pred, 1),
        'category': get_category(pred)
    })

if __name__ == '__main__':
    print("Flask server start ho raha hai...")
    app.run(debug=True, port=5000)