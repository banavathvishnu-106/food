# NutriAI - Smart Food Recommendations

## Project Overview
NutriAI is a personalized food and health recommendation web application. It combines rule-based safety filtering with a machine learning engine to provide highly accurate, context-aware nutritional guidance.

## Architecture
- **Frontend**: Vanilla HTML/CSS/JS with a highly premium, modern, glassmorphic design. Mobile responsive and minimal.
- **Backend**: Python Flask API to handle recommendation requests.
- **Machine Learning**: Scikit-learn RandomForestClassifier trained to predict the most suitable foods for users based on their health profiles, time of day, and activity levels.
- **Safety Layer**: Rule-based filtering (e.g., removing high sugar foods for users with diabetes).

## Getting Started

### 1. Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 2. Train the Model
A sample dataset is provided in `backend/model/dataset.csv`. Before starting the server, run the training script to generate the models:
```bash
cd backend
python model/train_model.py
```
This will generate `food_model.pkl`, `scaler.pkl`, and `foods.csv` in the `backend/model/` directory.

### 3. Run the Backend Server
```bash
cd backend
python app.py
```
The server will start on `http://localhost:5000`.

### 4. Open the App
The frontend is served directly by the Flask server. Once the server is running, simply navigate to `http://localhost:5000` in your web browser.

## Features Included
1. **User Profile System**: Input age, weight, height, health conditions (Diabetes, BP), activity level, and time of day.
2. **Smart Recommendation Engine**: Hybrid model combining rule-based safety and a trained Random Forest model.
3. **Beautiful UI**: Modern dashboard with insights, interactive feedback buttons, and smooth animations.
4. **Feedback Loop API**: API endpoint prepared for storing user accept/reject actions.
