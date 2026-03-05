🏠 Bangalore House Price Prediction

An end-to-end machine learning web application that predicts house prices in Bangalore based on location, total square feet, and number of bedrooms (BHK).
The model is trained using Ridge Regression and deployed using Flask with a clean frontend


📌 Project Overview

Buying a house in Bangalore depends on multiple factors like location, size, and BHK.
This project uses machine learning to estimate house prices and provides a simple web interface for users to get predictions instantly.

## 📊 Dataset

This project uses the **Bengaluru House Price Dataset**.

You can download the dataset from Kaggle:

👉 https://www.kaggle.com/datasets/amitabhajoy/bengaluru-house-price-data

After downloading, place the `Bengaluru_House_Data.csv` file inside the project folder before running the application.

🚀 Features

    1.Data cleaning and preprocessing

    2.Outlier removal and feature engineering

    3.Ridge Regression model with hyperparameter tuning

    4.Flask backend API

    5.Interactive frontend using HTML, CSS, and JavaScript

    6.Model serialization using Pickle


🧠 Machine Learning Workflow

    Dataset cleaning (handling nulls, formatting sqft values)

    Feature engineering (bhk, price_per_sqft)

    Outlier removal based on sqft and price distribution

    One-hot encoding of locations

    Train-test split

    Ridge Regression training

    Hyperparameter tuning using GridSearchCV

    Model evaluation using R² score

    Model serialization using Pickle

    
    🧠 Machine Learning Workflow

Dataset cleaning (handling nulls, formatting sqft values)

Feature engineering (bhk, price_per_sqft)

Outlier removal based on sqft and price distribution

One-hot encoding of locations

Train-test split

Ridge Regression training

Hyperparameter tuning using GridSearchCV

Model evaluation using R² score

Model serialization using Pickle

Deployment using Flask