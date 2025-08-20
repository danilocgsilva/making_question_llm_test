from flask import Flask, render_template
from src.fn import message

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html', message=message())

if __name__ == "__main__":
    app.run(debug=True)
