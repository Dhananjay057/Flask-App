from flask import Flask, jsonify , request
from dotenv import load_dotenv
import pymongo
import os

load_dotenv()

client = pymongo.MongoClient(os.getenv('MONGO_URI'))
db = client.test
collection = db['flask-tutorial']

app = Flask(__name__)

@app.route('/submit', methods=['POST'])
def submit():
    form_data = dict(request.json)
    collection.insert_one(form_data)
    return 'Form data submitted successfully!'

@app.route('/view')
def view():
    data = list(collection.find())

    for i in data:
        print(i)

        del i['_id']

    data = { 'data': data}
    return jsonify(data)

if __name__ == '__main__':

    app.run(host='0.0.0.0', port=9000, debug=True)