# Customer Churn Prediction

## Project Overview
A machine learning project that predicts whether a telecom customer is likely to leave a company's services.

The project uses customer information, service details, contract information, and billing details to predict customer churn.


## Live Demo

🚀 **Try the application:** [Customer Churn Prediction](https://customer-churn-prediction-1-1wmg.onrender.com/)


## Objective
- Predict customer churn using machine learning.
- Identify customers who are likely to leave.
- Help businesses understand customer retention risks.

## Technologies Used
- Python
- Pandas and NumPy
- Scikit-learn
- Matplotlib and Seaborn
- Streamlit
- Joblib
- Render

## Machine Learning Models
The following classification algorithms were implemented and evaluated:
- Logistic Regression
- K-Nearest Neighbors
- Decision Tree
- Random Forest
- Support Vector Machine
- Gradient Boosting

A tuned Random Forest model was selected as the final model.

## Model Performance
- Accuracy: 77.47%
- Churn Precision: 56%
- Churn Recall: 75%
- Churn F1-score: 64%

## Features
- Customer information
- Internet and phone services
- Contract details
- Payment method
- Monthly charges
- Total charges
- Customer tenure

## Deployment
The application is built using Streamlit and deployed on Render.

## Project Files
- `app.py` — Streamlit application
- `customer_churn_model.pkl` — Trained machine learning model
- `feature_columns.pkl` — Encoded feature names
- `requirements.txt` — Project dependencies

## Author
Machine Learning Project

