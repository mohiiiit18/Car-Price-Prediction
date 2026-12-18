import streamlit as st
import pandas as pd
import joblib
from pathlib import Path
from datetime import date


# page setup

st.set_page_config(
    page_title="Used Car Price Estimator",
    page_icon="car",
    layout="wide"
)

st.markdown(
    """
    <style>
    .block-container { max-width: 1100px; padding-top: 2rem; }
    h1, h2, h3 { letter-spacing: 0; color: #000000; }
    [data-testid="stMetric"] {
        background: #f6f8fb;
        border: 1px solid #e5e9ef;
        border-radius: 8px;
        padding: 1rem;
        color: #000000;
    }
    [data-testid="stMetricLabel"],
    [data-testid="stMetricLabel"] p,
    [data-testid="stMetricValue"] {
        color: #000000 !important;
    }
    [data-testid="stMetricValue"] * {
        color: #000000 !important;
    }
    .stButton button { min-height: 3rem; font-weight: 700; }
    </style>
    """,
    unsafe_allow_html=True
)


# paths

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "models" / "car_price_model.pkl"
CURRENT_YEAR = date.today().year


# load the saved model

@st.cache_resource
def load_model():

    if not MODEL_PATH.exists():

        st.error(
            f"Model file not found:\n{MODEL_PATH}"
        )

        st.stop()

    return joblib.load(MODEL_PATH)


model = load_model()


# title

st.markdown(
    """
    <h1 style="text-align:center; margin-bottom:0.25rem;">
        Used Car Price Estimator
    </h1>
    <p style="text-align:center; color:#5f6b7a; margin-bottom:1.5rem;">
        Get a quick, data-informed estimate for a car you are buying or selling.
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()


# sidebar info

with st.sidebar:

    st.header("How it works")

    st.write(
        "The estimate uses details about the car and patterns learned "
        "from historical used-car listings."
    )

    st.caption("This is an estimate, not a formal valuation.")

    st.divider()

    st.subheader("Details used")

    st.write(
        "Year, purchase price, mileage, fuel, seller type, "
        "transmission, ownership history, and car age."
    )

    st.divider()

    st.subheader("Keep in mind")

    st.write(
        "Condition, service history, location, and market demand can "
        "change the actual price."
    )


# car details inputs

st.header("Tell us about the car")
st.caption("Use the details shown in the registration documents or listing.")

col1, col2 = st.columns(2)


# left column

with col1:

    year = st.number_input(
        "Manufacturing year",
        min_value=1990,
        max_value=CURRENT_YEAR,
        value=min(2018, CURRENT_YEAR),
        step=1
    )

    # price is entered in rupees
    present_price_rupees = st.number_input(
        "Current or original price (₹)",
        min_value=1000.0,
        max_value=100000000.0,
        value=900000.0,
        step=10000.0,
        format="%.0f"
    )

    driven_kms = st.number_input(
        "Kilometers driven",
        min_value=0,
        max_value=1000000,
        value=30000,
        step=1000
    )


# right column

with col2:

    fuel_type = st.selectbox(
        "Fuel type",
        [
            "Petrol",
            "Diesel",
            "CNG"
        ]
    )

    selling_type = st.selectbox(
        "Seller type",
        [
            "Dealer",
            "Individual"
        ]
    )

    transmission = st.selectbox(
        "Transmission",
        [
            "Manual",
            "Automatic"
        ]
    )

    owner = st.number_input(
        "Previous owners",
        min_value=0,
        max_value=3,
        value=0,
        step=1
    )


# calculate extra values for the model

car_age = CURRENT_YEAR - year

# model expects present price in lakhs

present_price_lakhs = (
    present_price_rupees / 100000
)


# summary cards

st.divider()

info_col1, info_col2, info_col3 = st.columns(3)

with info_col1:

    st.metric(
        "Car age",
        f"{car_age} years"
    )

with info_col2:

    st.metric(
        "Current price",
        f"₹{present_price_rupees:,.0f}"
    )

with info_col3:

    st.metric(
        "Price in lakhs",
        f"{present_price_lakhs:.2f} L"
    )


# predict button

st.divider()

predict_button = st.button(
    "Estimate selling price",
    use_container_width=True,
    type="primary"
)


# prediction code

if predict_button:

    # check inputs

    if year > CURRENT_YEAR:

        st.error(
            f"Manufacturing year cannot be later than {CURRENT_YEAR}."
        )

        st.stop()


    if present_price_rupees <= 0:

        st.error(
            "Present Price must be greater than ₹0."
        )

        st.stop()


    if driven_kms < 0:

        st.error(
            "Driven Kilometers cannot be negative."
        )

        st.stop()


    # make input dataframe

    input_data = pd.DataFrame({

        "Year": [year],

        # send price in lakhs, not rupees

        "Present_Price": [
            present_price_lakhs
        ],

        "Driven_kms": [
            driven_kms
        ],

        "Fuel_Type": [
            fuel_type
        ],

        "Selling_type": [
            selling_type
        ],

        "Transmission": [
            transmission
        ],

        "Owner": [
            owner
        ],

        "Car_Age": [
            car_age
        ]
    })


    # run prediction

    try:

        prediction = model.predict(
            input_data
        )

        # output is in lakhs

        predicted_price_lakhs = float(
            prediction[0]
        )

        # convert to rupees for display

        predicted_price_rupees = (
            predicted_price_lakhs * 100000
        )


        # show result

        st.success("Estimate ready")

        st.header("Estimated selling price")

        result_col1, result_col2 = st.columns(2)

        with result_col1:

            st.metric(
                "Estimated Selling Price",
                f"₹{predicted_price_rupees:,.0f}"
            )

        with result_col2:

            st.metric(
                "Price in Lakhs",
                f"₹{predicted_price_lakhs:.2f} L"
            )


        # warn if result seems too high

        if (
            predicted_price_lakhs
            > present_price_lakhs * 2
        ):

            st.warning(
                """
                ⚠️ The predicted selling price is unusually
                high compared with the present price.

                This may indicate that the trained model
                needs further improvement or that the input
                combination is outside the training data range.
                """
            )


        # show the values used

        st.subheader("Your car details")

        display_data = pd.DataFrame({

            "Feature": [

                "Manufacturing Year",

                "Present Price",

                "Driven Kilometers",

                "Fuel Type",

                "Selling Type",

                "Transmission",

                "Previous Owners",

                "Car Age"
            ],

            "Value": [

                str(year),

                f"₹{present_price_rupees:,.0f}",

                f"{driven_kms:,} km",

                fuel_type,

                selling_type,

                transmission,

                str(owner),

                f"{car_age} years"
            ]
        })

        st.dataframe(
            display_data,
            use_container_width=True,
            hide_index=True
        )


    except Exception as e:

        st.error(
            f"❌ Prediction failed: {e}"
        )


# workflow section

st.divider()

st.header("Behind the estimate")

workflow_col1, workflow_col2, workflow_col3, workflow_col4 = (
    st.columns(4)
)

with workflow_col1:

    st.info(
        """
        **1. Data**

        Historical used-car data
        """
    )

with workflow_col2:

    st.info(
        """
        **2. Processing**

        Cleaning + Feature Engineering
        """
    )

with workflow_col3:

    st.info(
        """
        **3. Training**

        Regression Models
        """
    )

with workflow_col4:

    st.info(
        """
        **4. Prediction**

        Estimated Selling Price
        """
    )


# about section

st.divider()

st.header("About this tool")

st.write(
    """
    This project was developed as part of the CodeAlpha
    Data Science Internship.

    The objective is to predict the selling price of a
    used car using Machine Learning.

    The project includes:

    • Data preprocessing

    • Exploratory Data Analysis

    • Feature engineering

    • One-hot encoding

    • Regression model training

    • Model evaluation

    • Best model selection

    • Streamlit application
    """
)


# footer

st.divider()

st.caption("Used Car Price Estimator | CodeAlpha Data Science Internship")