# app.py
from flask import Flask, request, jsonify
import pickle

app = Flask(__name__)

# Load model
model = pickle.load(open("model.pkl", "rb"))

@app.route('/')
def home():
    return "Welcome to the Iris Prediction API 🌸"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()  # Get input from user
    features = data['features']  # Example: [5.1, 3.5, 1.4, 0.2]
    prediction = model.predict([features])
    return jsonify({'prediction': prediction.tolist()})

if __name__ == '__main__':
    app.run(debug=True)
