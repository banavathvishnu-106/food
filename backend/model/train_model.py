import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import joblib
import os

def train():
    # Load dataset
    current_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(current_dir, 'dataset.csv')
    df = pd.read_csv(data_path)

    # Features and target
    # time_of_day: 0=Morning, 1=Afternoon, 2=Evening
    # activity_level: 0=Low, 1=Medium, 2=High
    # bp: 0=Normal, 1=High
    # diabetes: 0=No, 1=Yes
    
    # We will train a model to predict 'is_healthy' (1=Yes, 0=No) based on user profile + food stats
    # Actually, recommendation should be ranking foods.
    # To simplify, we will predict if a food is a "good fit" (is_healthy) for the user.
    
    features = ['age', 'weight', 'height', 'diabetes', 'bp', 'activity_level', 'time_of_day', 'calories', 'protein', 'sugar']
    X = df[features]
    y = df['is_healthy']

    # Handle missing values
    X.fillna(X.mean(), inplace=True)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # Train Random Forest
    rf = RandomForestClassifier(n_estimators=100, random_state=42)
    rf.fit(X_train_scaled, y_train)

    accuracy = rf.score(X_test_scaled, y_test)
    print(f"Model trained with test accuracy: {accuracy:.2f}")

    # Save model and scaler
    joblib.dump(rf, os.path.join(current_dir, 'food_model.pkl'))
    joblib.dump(scaler, os.path.join(current_dir, 'scaler.pkl'))
    
    # Also save the unique foods for the recommendation engine
    foods_df = df[['food_item', 'calories', 'protein', 'sugar']].drop_duplicates()
    foods_df.to_csv(os.path.join(current_dir, 'foods.csv'), index=False)
    print("Saved model, scaler, and foods database.")

if __name__ == "__main__":
    train()
