from flask import Flask, render_template, request
import pickle
import numpy as np

model = pickle.load(open('placement_model.pkl', 'rb'))
scaler = pickle.load(open('scaler.pkl', 'rb'))

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    cgpa = float(request.form['cgpa'])
    iq = float(request.form['iq'])
    new_data = scaler.transform([[cgpa, iq]])
    prediction = model.predict(new_data)[0]

    result = "🎉 You are likely to be PLACED!" if prediction == 1 else "😞 Not placed — keep improving!"
    return render_template('index.html', prediction=result)

if __name__ == '__main__':
    app.run(debug=True)
