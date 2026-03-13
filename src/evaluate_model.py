import joblib
from sklearn.metrics import mean_absolute_error, r2_score
from preprocess import load_data

X_train, X_test, y_train, y_test = load_data()

model = joblib.load("../models/congestion_model.pkl")

pred = model.predict(X_test)

mae = mean_absolute_error(y_test, pred)
r2 = r2_score(y_test, pred)

print("Mean Absolute Error:", mae)
print("R2 Score:", r2)