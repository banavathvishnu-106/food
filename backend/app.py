import os
from flask import Flask, request, jsonify, send_from_directory

import pandas as pd
import joblib
import numpy as np

app = Flask(__name__, static_folder='../frontend')

# Load Model
MODEL_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'model')
try:
    rf_model = joblib.load(os.path.join(MODEL_DIR, 'food_model.pkl'))
    scaler = joblib.load(os.path.join(MODEL_DIR, 'scaler.pkl'))
    foods_df = pd.read_csv(os.path.join(MODEL_DIR, 'foods.csv'))
except Exception as e:
    print("Warning: Model not found. Please train the model first.")
    rf_model = None
    scaler = None
    foods_df = pd.DataFrame()

@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    if os.path.exists(os.path.join(app.static_folder, path)):
        return send_from_directory(app.static_folder, path)
    return serve_index()

@app.route('/api/recommend', methods=['POST'])
def recommend():
    if rf_model is None or scaler is None:
        return jsonify({"error": "Model is not trained yet."}), 500

    data = request.json
    try:
        age = float(data.get('age', 30))
        weight = float(data.get('weight', 70))
        height = float(data.get('height', 170))
        diabetes = int(data.get('diabetes', 0))
        bp = int(data.get('bp', 0))
        activity_level = int(data.get('activity_level', 1))
        time_of_day = int(data.get('time_of_day', 1))
    except ValueError:
        return jsonify({"error": "Invalid input data format."}), 400

    # Rule-based safety filter
    safe_foods = foods_df.copy()
    if diabetes == 1:
        safe_foods = safe_foods[safe_foods['sugar'] < 10]
    if bp == 1:
        # Assuming we don't have sodium, we might restrict high calories or high sugar as a proxy
        safe_foods = safe_foods[safe_foods['calories'] < 300]
    
    if safe_foods.empty:
        return jsonify({"message": "No safe food recommendations found based on your medical conditions."}), 404

    # ML Prediction for ranking
    predictions = []
    for _, row in safe_foods.iterrows():
        # Feature order: age, weight, height, diabetes, bp, activity_level, time_of_day, calories, protein, sugar
        features = np.array([[
            age, weight, height, diabetes, bp, activity_level, time_of_day,
            row['calories'], row['protein'], row['sugar']
        ]])
        features_scaled = scaler.transform(features)
        
        # Predict probability of being 'healthy' for this user context
        prob = rf_model.predict_proba(features_scaled)[0][1] # Probability of class 1
        
        predictions.append({
            "food_item": row['food_item'],
            "calories": row['calories'],
            "protein": row['protein'],
            "sugar": row['sugar'],
            "confidence": round(prob * 100, 2)
        })

    # Sort by confidence descending
    predictions.sort(key=lambda x: x['confidence'], reverse=True)
    
    # Return top 3 recommendations
    return jsonify({
        "recommendations": predictions[:3]
    })

@app.route('/api/feedback', methods=['POST'])
def feedback():
    # In a real system, this would write back to the database to improve the model over time.
    data = request.json
    print(f"Feedback received: {data}")
    return jsonify({"status": "success", "message": "Feedback recorded."})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
