from flask import Flask, render_template, request
from src.fn import message

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    return render_template('index.html', model_view=message(request))

if __name__ == "__main__":
    app.run(debug=True)
