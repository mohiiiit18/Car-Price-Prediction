# Used Car Price Estimator

A simple Streamlit app that estimates the selling price of a used car. Enter basic details about the car, and the app will return a predicted price in Indian rupees.

The project covers data cleaning, exploratory analysis, feature engineering, model training, and a small web interface.

## What you can do

- Enter the car's year, current price, and mileage
- Choose the fuel type, seller type, and transmission
- Add the number of previous owners
- Get an estimated selling price in rupees and lakhs
- Review the details used for the estimate

The estimate is meant to be a starting point. The final price can change based on the car's condition, service history, location, accident history, and local market demand.

## Details used

The model looks at:

- Manufacturing year
- Present price
- Kilometers driven
- Fuel type
- Seller type
- Transmission
- Previous owners
- Car age

## Models tried

I trained and compared three regression models:

- Linear Regression
- Decision Tree Regression
- Random Forest Regression

The model with the best R² score was saved and used in the Streamlit app.

## How the project works

```text
Car dataset
   ↓
Clean the data
   ↓
Explore patterns
   ↓
Create useful features
   ↓
Split the data
   ↓
Encode categories
   ↓
Train and compare models
   ↓
Save the best model
   ↓
Use it in the Streamlit app
```

## Run it locally

Requires Python 3.13 (or 3.12+, as required by `numpy` and `scipy`).

First, install the required packages:

```powershell
python -m pip install -r requirements.txt
```

Then start the app:

```powershell
streamlit run app.py
```

Open the local address shown by Streamlit in your browser.

## Deployment

- **Main file path:** `app.py`
- **Dependencies:** `requirements.txt` (runtime packages only, UTF-8 encoded)
- **Python version:** `.python-version` (`3.13`)

## Project files

- `app.py` - Streamlit interface and prediction logic
- `data/` - Used car dataset (`car data.csv`)
- `models/` - Saved machine learning model (`car_price_model.pkl`)
- `notebooks/` - Analysis and model training notebook (`car_price_prediction.ipynb`)
- `requirements.txt` - Production runtime dependencies
- `.python-version` - Target Python version for deployment platforms
