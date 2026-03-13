import joblib
from sklearn.ensemble import RandomForestRegressor
from preprocess import load_data

X_train, X_test, y_train, y_test = load_data()

model = RandomForestRegressor(
    n_estimators=300,
    max_depth=10,
    random_state=42
)

model.fit(X_train, y_train)

joblib.dump(model, "../models/congestion_model.pkl")

print("Model trained and saved")