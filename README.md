# 🚗 Car Price Prediction

## Project Overview
Car Price Prediction is a Machine Learning project that estimates the price of a used car based on its specifications.

The project uses a dataset containing used car information and applies different Machine Learning algorithms to find the most suitable model for price prediction.

## Dataset
The dataset contains **5,997 rows and 10 columns** describing used cars.

The dataset includes:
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
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Joblib

## Machine Learning Models
The following algorithms were tested:
- Linear Regression
- Decision Tree Regressor
- K-Nearest Neighbors (KNN)
- Support Vector Regression (SVR)
- Random Forest Regressor

### Final Model
The selected model is **Random Forest Regressor** with:
- Number of Estimators: 200
- Maximum Depth: 15

## Model Evaluation
The final model achieved the following results:

| Metric | Value |
|---|---:|
| R² Score | 0.6856 |
| MAE | 643,532.85 BDT |
| RMSE | 3,236,869.96 BDT |

## Web Application
The project includes a web application built using Streamlit.

Users can enter the following car specifications:
- Brand
- Model
- Transmission
- Fuel Type
- Year of Manufacture
- Engine Capacity
- Kilometers Run

The application predicts and displays the estimated car price.

## Run the Project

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

4. Run the Streamlit application:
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
├── app.py
├── inspect_data.py
├── Car_Price_Prediction.ipynb
├── Car_Price_Prediction_App.ipynb
├── requirements.txt
├── .gitignore
├── README.md
└── .devcontainer/
    └── devcontainer.json
```

## Currency Note
The dataset contains prices in **Bangladeshi Taka (BDT)**. Therefore, all predicted prices are displayed in BDT.

## Disclaimer
This project is for educational purposes. The predicted prices are estimates and may differ from actual market prices.
