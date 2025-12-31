🩺 SweetAware+ – Diabetes Prediction System

SweetAware+ is an end-to-end Machine Learning–based Diabetes Prediction System designed to help users assess the risk of diabetes using clinically relevant health parameters. The project demonstrates a complete ML lifecycle, from data preprocessing and model training to API deployment and containerization.

This project is built with a strong focus on clean architecture, scalability, and real-world deployment practices, making it suitable for academic evaluation, internships, and portfolio showcase.


🚀 Key Features

🔍 Accurate diabetes prediction using supervised machine learning

🧠 Robust data preprocessing (encoding, scaling, validation)

⚡ FastAPI-based REST API for real-time predictions

📦 Dockerized application for easy deployment

🌐 Simple frontend interface for user interaction

📊 Prediction dataset included for testing

🧩 Clear project flow explained using Mermaid flowcharts

🔒 Input validation using Pydantic schemas



🏗️ System Architecture

User enters health details via frontend or API

Input data is validated using Pydantic

Data preprocessing matches training pipeline

Trained ML model predicts diabetes risk

Result is returned as a JSON response



🛠️ Tech Stack

Programming Language: Python

Machine Learning: Scikit-learn (SVM Classifier)

Backend API: FastAPI

Data Validation: Pydantic

Frontend: HTML, CSS, JavaScript

Deployment: Docker

Visualization: Mermaid Flowcharts



📁 Project Structure

├── app.py                  # FastAPI application
├── model.py                # Model training & preprocessing
├── diabetes_model.pkl      # Trained ML model
├── user_input.py           # Pydantic schema
├── dataset/                # Training & prediction data
├── static/                 # Frontend files
├── templates/              # HTML templates
├── Dockerfile              # Docker configuration
├── requirements.txt        # Dependencies
└── README.md               # Project documentation



📊 Input Parameters

Gender

Age

Hypertension

Heart Disease

Smoking History

BMI

HbA1c Level

Blood Glucose Level



▶️ How to Run the Project

1️⃣ Clone the Repository
git clone <your-repo-url>
cd sweetaware-plus

2️⃣ Create & Activate Virtual Environment
python -m venv myenv
myenv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Run FastAPI Server
uvicorn app:app --reload

5️⃣ Access the Application

API Docs: http://127.0.0.1:8000/docs

Web Interface: http://127.0.0.1:8000


🎯 Why SVM?

Support Vector Machine (SVM) was chosen due to:

High performance on structured medical datasets

Strong generalization ability

Effectiveness with high-dimensional data

Robust decision boundaries


👨‍💻 Author

Bhrahmit Kumavat
Computer Science Engineering (AI Focus)
Machine Learning & FastAPI Enthusiast