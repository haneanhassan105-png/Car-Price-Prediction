# 🚗 Car Price Prediction

## Project Overview
Car Price Prediction is a Machine Learning project that estimates the price of a used car based on its specifications.

The project uses a dataset containing used car information and applies different Machine Learning algorithms to find a suitable model for price prediction.

## Dataset
The dataset contains 5,997 records and 10 columns, including:

- Car Brand
- Car Model
- Transmission
- Fuel Type
- Year of Manufacture
- Engine Capacity
- Kilometers Run
- Car Price
- Car Age
- Car Title

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib
- Git & GitHub

## Machine Learning Models
Several regression algorithms were tested and compared:

- Linear Regression
- Decision Tree Regressor
- K-Nearest Neighbors (KNN)
- Support Vector Regression (SVR)
- Random Forest Regressor

The selected model is Random Forest Regressor with 200 trees and a maximum depth of 15.

## Model Evaluation

The final model achieved the following results on the test set:

| Metric | Result |
|---|---:|
| R² Score | 0.6856 |
| MAE | 643,532.85 BDT |
| RMSE | 3,236,869.96 BDT |

## Application
A Streamlit web application allows users to enter seven car specifications and receive an estimated car price.

The application displays predicted prices in Bangladeshi Taka (BDT).

## How to Run the Project

1. Clone the repository:

```bash
git clone https://github.com/haneanhassan105-png/Car-Price-Prediction.git
```

2. Navigate to the project folder:

```bash
cd Car-Price-Prediction
```

3. Install the required libraries:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
streamlit run app.py
```

## Project Structure

```text
Car-Price-Prediction/
│
├── dataset/
│   └── UsedCarInfo.csv
│
├── models/
│   └── car_price_model.pkl
│
├── .devcontainer/
│   └── devcontainer.json
│
├── Car_Price_Prediction.ipynb
├── Car_Price_Prediction_App.ipynb
├── inspect_data.py
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Currency Note
The original dataset uses Bangladeshi Taka (BDT). All predicted prices are displayed in BDT.

## Disclaimer
This project is developed for educational purposes. Predicted prices are estimates and may differ from actual market prices.
