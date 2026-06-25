from flask import Flask, request, jsonify
from flask_cors import CORS
from predict import predict_sentiment

app = Flask(__name__)
CORS(app)

@app.route('/predict', methods=['POST'])
def predict():
    text = request.json['text']
    return jsonify(predict_sentiment(text))

if __name__ == '__main__':
    app.run(debug=True)
