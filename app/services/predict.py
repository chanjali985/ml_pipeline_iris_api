import numpy as np
import joblib
import logging
import os
from app.schemas.iris import IrisInput

# Load model and scaler
model = joblib.load("app/models/iris_model.joblib")
scaler = joblib.load("app/models/scaler.joblib")

# Class labels
class_map = {0: "setosa", 1: "versicolor", 2: "virginica"}

# Setup logging
os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    filename="logs/iris_api.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def predict_species(data: IrisInput):
    logging.info(f"Received input: {data.dict()}")

    try:
        input_array = np.array([[data.sepal_length, data.sepal_width, data.petal_length, data.petal_width]])
        scaled = scaler.transform(input_array)
        prediction = model.predict(scaled)[0]
        predicted_class = class_map[prediction]

        logging.info(f"Prediction result: {predicted_class} (index: {prediction})")

        return {
            "predicted_class": predicted_class,
            "class_index": int(prediction)
        }

    except Exception as e:
        logging.error(f"Prediction error: {str(e)}")
        return {"error": "Prediction failed"}
