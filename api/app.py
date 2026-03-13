from flask import Flask, request, jsonify
import numpy as np
import joblib

app = Flask(__name__)

model = joblib.load("../models/congestion_model.pkl")

@app.route("/predict_congestion", methods=["POST"])
def predict():

    data = request.json

    features = np.array([
        data["flights_per_hour"],
        data["arrival_rate"],
        data["runway_capacity"],
        data["weather_severity"],
        data["gate_occupancy"]
    ]).reshape(1, -1)

    prediction = model.predict(features)[0]

    return jsonify({
        "predicted_congestion_index": float(prediction)
    })


if __name__ == "__main__":
    app.run(debug=True)