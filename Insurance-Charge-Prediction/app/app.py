from flask import Flask, render_template, request
import pandas as pd
import pickle

def load_model():
    return open(r'C:\Users\yahaf\OneDrive\Desktop\Insurance-Charge-Prediction\model\insurancemodelf.pkl', 'rb')

def predict(reuest_data):
    model = pickle.load(load_model())
    age = int(reuest_data.get('age', 18))
    sex = reuest_data.get('sex', "")
    bmi = float(reuest_data.get('bmi', 0.0))
    children = int(reuest_data.get('children', 0))
    smoker = reuest_data.get('smoker', "no")
    region = reuest_data.get('region', "northwest") 
    new_data=pd.DataFrame({'age':age,'sex':sex,'bmi':bmi,'children':children,'smoker':smoker,'region':region},index=[0])
    new_data['smoker']=new_data['smoker'].map({'yes':1,'no':0})
    new_data=new_data.drop(new_data[['sex','region']],axis=1)
    result=model.predict(new_data)
    return str(result[0])

app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def predict_result():
    request_data = request.form
    prediction = predict(request_data)
    return render_template("index.html", ahmed=prediction)

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html") 


if __name__ == '__main__':
    app.run(port=7060)

