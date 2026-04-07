# from flask import Flask , request, render_template
# from datetime import datetime
# from dotenv import load_dotenv
# import pymongo
# import os

# load_dotenv()

# client = pymongo.MongoClient(os.getenv('MONGO_URI'))
# db = client.test
# collection = db['flask-tutorial']

# app = Flask(__name__)

# @app.route('/')
# def home():

#     day_of_the_week = datetime.now().strftime('%A')
#     current_time = datetime.now().strftime('%H:%M:%S')
#     return render_template('index.html', day_of_the_week=day_of_the_week, current_time=current_time)

# # @app.route('/api')
# # def name():
# #     name = request.values.get('name')
# #     age = request.values.get('age')
# #     return {'name': name, 'age': age}

# @app.route('/time')
# def time():
#     current_time = datetime.now().strftime('%H:%M:%S')
#     return current_time

# @app.route('/submit', methods=['POST'])
# def submit():
#     form_data = dict(request.form)
#     collection.insert_one(form_data)
#     return 'Form data submitted successfully!'

# @app.route('/view')
# def view():
#     data = list(collection.find())

#     for i in data:
#         print(i)

#         del i['_id']

#     data = { 'data': data}
#     return data

# if __name__ == '__main__':

#     app.run(debug=True)