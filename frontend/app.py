from flask import Flask, jsonify, request, render_template
from datetime import datetime
import requests
import os

app = Flask(__name__)

BACKEND_URL = os.getenv('BACKEND_URL', 'http://localhost:9000')

@app.route('/')
def home():

    day_of_the_week = datetime.now().strftime('%A')
    current_time = datetime.now().strftime('%H:%M:%S')
    return render_template('index.html', day_of_the_week=day_of_the_week, current_time=current_time)

@app.route('/submit', methods=['POST'])
def submit():
    form_data = dict(request.form)
    requests.post(BACKEND_URL + '/submit', json=form_data)
    return 'Form data submitted successfully!'

@app.route('/get_data')
def get_data():
    response = requests.get(BACKEND_URL + '/view')
    data = response.json()
    return data


if __name__ == '__main__':

    app.run(host='0.0.0.0', port=8000, debug=True)