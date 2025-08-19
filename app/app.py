# app.py
from flask import Flask, jsonify
from src.fn import message

app = Flask(__name__)

@app.route('/', methods=['GET'])
def hello():
    """
    Simple endpoint that returns a JSON greeting.
    """
    return jsonify(message=message()), 200


if __name__ == "__main__":
    # Run the app in debug mode on http://127.0.0.1:5000
    app.run(debug=True)
