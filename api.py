from flask import Flask, request, jsonify
from src.model import load_model

app = Flask(__name__)
model = load_model()

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    X = [[data["temperature"], data["population"]]]
    prediction = model.predict(X)[0]
    return jsonify({"prediction": prediction})

if __name__ == "__main__":
    app.run(debug=True)
