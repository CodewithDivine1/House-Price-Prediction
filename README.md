# California House Price Prediction

## Project Overview
This project uses Machine Learning to predict California housing prices based on housing and demographic features.

A Random Forest Regressor was developed and deployed through an interactive Streamlit application.

## Dataset
- Source: California Housing Dataset (Scikit-learn)
- Records: 20,640
- Features: 8
- Target: Median house value

## Machine Learning Models
Two regression models were trained and compared:

1. Linear Regression
2. Random Forest Regression

## Final Model Performance

The selected Random Forest model achieved:

- Mean Absolute Error (MAE): 0.330
- R² Score: 0.799

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Joblib
- Streamlit

## Application Features
- Interactive housing information inputs
- House price predictions
- User-friendly interface

## How to Run the Project

1. Clone this repository.
2. Install dependencies:

   pip install -r requirements.txt

3. Run the Streamlit application:

   streamlit run Streamlit_app.py

## Author
Divine

## Disclaimer
Predictions are estimates based on California area-level housing data and are not guaranteed market prices.