from flask import Flask, render_template, request
import pickle
import os

app = Flask(__name__)

# --------------------------------------------------------
# LOAD MODEL (ABSOLUTE PATH)
# --------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "..", "models", "model.pkl")

with open(model_path, "rb") as f:
    model = pickle.load(f)

# --------------------------------------------------------
# HOME PAGE
# --------------------------------------------------------
@app.route('/')
def home():
    return render_template('index.html')

# --------------------------------------------------------
# PREDICTION ROUTE
# --------------------------------------------------------
@app.route('/predict', methods=['POST'])
def predict():

    try:
        # SAFE reading from form (NO KeyError)
        under_construction = float(request.form.get('under_construction', 0))
        rera = float(request.form.get('rera', 0))
        bhk = float(request.form.get('bhk', 0))
        size = float(request.form.get('size', 0))
        ready_to_move = float(request.form.get('ready_to_move', 0))
        resale = float(request.form.get('resale', 0))
        longitude = float(request.form.get('longitude', 0))
        latitude = float(request.form.get('latitude', 0))

        # EXACT SAME ORDER AS TRAINING
        features = [[
            under_construction,
            rera,
            bhk,
            size,
            ready_to_move,
            resale,
            longitude,
            latitude
        ]]

        prediction = model.predict(features)[0]

        return render_template(
            'index.html',
            prediction_text=f"Predicted House Price: ₹ {round(prediction, 2)}"
        )

    except Exception as e:
        return render_template(
            'index.html',
            prediction_text=f"Error: {str(e)}"
        )

# --------------------------------------------------------
# RUN APP
# --------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
