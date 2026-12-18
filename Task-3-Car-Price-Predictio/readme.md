# Used Car Price Estimator

A Streamlit application that estimates a used car's selling price from its year, price, mileage, fuel type, seller type, transmission, ownership history, and age.

This project was developed as part of the CodeAlpha Data Science Internship.

The complete workflow includes:

- Data preprocessing
- Exploratory Data Analysis
- Feature engineering
- Categorical encoding
- Model training
- Model evaluation
- Best model selection
- Streamlit web application

---

## What the app does

It combines the car details entered in the interface with a saved regression model to show an estimated selling price in rupees and lakhs.

Actual prices vary with vehicle condition, service history, location, and market demand.

---

## Details used

The model uses:

- Year
- Present Price
- Driven Kilometers
- Fuel Type
- Selling Type
- Transmission
- Owner
- Car Age

---

## Models explored

Three regression algorithms were evaluated:

1. Linear Regression
2. Decision Tree Regression
3. Random Forest Regression

The model with the best R² score was selected for the final application.

---

## Project workflow

```text
Dataset
   ↓
Data Cleaning
   ↓
Exploratory Data Analysis
   ↓
Feature Engineering
   ↓
Train/Test Split
   ↓
One-Hot Encoding
   ↓
Model Training
   ↓
Model Evaluation
   ↓
Best Model Selection
   ↓
Model Saving
   ↓
Streamlit Application
```

## Run locally

```powershell
python -m pip install -r requirements.txt
streamlit run app.py
```

Open the local URL shown by Streamlit.