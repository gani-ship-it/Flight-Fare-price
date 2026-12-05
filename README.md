# Flight Fare Price Prediction

A machine learning project that predicts flight ticket prices based on travel details such as airline, source, destination, departure time, arrival time, duration and number of stops.

**Live app:** Coming soon | **Dataset:** [Flight Price Prediction Dataset (Kaggle)](https://www.kaggle.com/datasets/shubhambathwal/flight-price-prediction)

## Problem

Flight ticket prices change depending on several factors, making it difficult for travellers to decide when and where to book tickets.

This project uses machine learning to predict flight ticket prices based on different flight-related features.

## Data

- Dataset contains flight booking information and ticket prices.
- Features include airline, source, destination, departure time, arrival time, duration, total stops and additional information.
- Target variable: `Price`.
- Performed data cleaning and preprocessing before training the models.
- Converted categorical features into numerical values for machine learning.

## What I did

1. Explored the dataset: checked data types, missing values, price distribution and feature relationships.
2. Cleaned the data: handled missing values and removed unnecessary information.
3. Prepared the features: extracted useful information from departure time, arrival time and duration.
4. Converted categorical data into numerical values using suitable encoding techniques.
5. Analysed relationships between flight features and ticket prices using visualizations.
6. Split the dataset into training and testing sets.
7. Trained and evaluated multiple machine learning regression models.
8. Compared model performance and selected the best-performing model.
9. Built a Streamlit application to predict flight ticket prices.

## Charts

![ScatterPlot](image/scatterplot_1.png)

![Series](image/series.png)

![Heatmap](image/heatmap.png)

![Scatterplot](image/scatterplot.png)

![Boxplot](image/boxplot.png)

![Histplot](image/histplot.png)

## Results

This project uses regression models because the goal is to predict a continuous numerical value (flight ticket price).

| Model | MAE | RMSE | R² Score |
|---|---|---|---|
| Linear Regression | [3043.25] | [5239.12] | [0.95] |
| Decision Tree Regressor | [3293.47] | [5554.80] | [0.94] |
| Random Forest Regressor | [4567.51] | [6827.35] | [0.91] |

**Best model:** [Linear Regression], selected based on its evaluation results.



## My Findings

- Flight prices vary depending on the airline and route.
- The number of stops can influence ticket prices.
- Departure time, arrival time and flight duration provide useful information for predicting prices.
- Some features have a stronger relationship with ticket prices than others.
- [Add your own experiment: what you tried and what changed.]

## App

The Streamlit application allows users to enter flight details and get an estimated ticket price.

![App Screenshot](image/app_screenshot.jpeg)

## How to Run

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

## Files

- `flight_fare_analysis.ipynb` – Complete project code, including data exploration, preprocessing, visualizations and model training.
- `app.py` – Streamlit application for flight price prediction.
- `flight_model.pkl` – Saved machine learning model.
- `preprocessor.pkl` – Saved preprocessing object (if used).
- `data/` – Dataset or dataset link.
- `images/` – Project charts and application screenshots.
- `requirements.txt` – Required Python libraries.

## Tools

Python, pandas, NumPy, scikit-learn, Matplotlib, Seaborn, Streamlit, Jupyter Notebook, GitHub.

*Built by GANESH K, BCA, Dr. B. B. Hegde First Grade College, Kundapura, during the AI/ML Project Training at MSDC, School of IT Skills, 2026.*
