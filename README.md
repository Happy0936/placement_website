# 🎓 Placement Prediction Web App

This project is a **Machine Learning-based Flask web application** that predicts whether a student is likely to be placed based on their **CGPA** and **IQ score**.  
It uses a trained ML model built in Python, and a modern frontend built using **HTML + CSS (Glassmorphism style)** with 3D moving background effects.

---

## 🔹 Features

- Predict placement using a trained ML model.
- User-friendly interface with beautiful design and interactive background.
- Secure input form for CGPA and IQ.
- Optional **login/signup system** for personalized predictions.
- Fully responsive and visually appealing design.

---

## 🔹 Technologies Used

- **Python** – Core programming language  
- **Flask** – Web framework for backend  
- **HTML / CSS / JavaScript** – Frontend design  
- **Pickle** – Saving ML model and scaler  
- **NumPy / Pandas / scikit-learn** – Machine learning  

---

## 🔹 How It Works

1. Users enter their **CGPA** and **IQ** in the input form.
2. Flask backend receives the data and scales it using the saved scaler.
3. The trained ML model predicts whether the student is likely to be placed.
4. The result is displayed dynamically on the web page.

---

## 🔹 Author
Happy – M.Tech Data Science Student

---

## 🔹 Project Structure

```text
placement_website/
│
├── app.py                  # Flask backend
├── placement_model.pkl     # Trained ML model
├── scaler.pkl              # Data scaler
├── templates/
│     └── index.html        # Frontend HTML page
├── static/                 # CSS and JS assets
├── users.json              # Optional: user login/signup data
└── README.md               # Project documentation

---
