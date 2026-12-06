Smart Retail Analytics & Demand Forecasting System

## Project Overview

The Smart Retail Analytics & Demand Forecasting Systemis a machine learning project designed to analyze historical retail sales data and predict product demand.

The project uses the Online Retail II dataset to explore sales patterns, prepare product-level demand data, train a Random Forest regression model, and visualize retail demand through an interactive Streamlit dashboard.

## Objectives

- Analyze historical retail sales data.
- Identify product-level demand patterns.
- Perform data cleaning and preprocessing.
- Create features for demand prediction.
- Train and evaluate a machine learning model.
- Visualize retail demand using an interactive dashboard.

## Technologies Used

- **Programming Language:** Python
- **Data Analysis:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn, Plotly
- **Machine Learning:** Scikit-learn
- **Model:** Random Forest Regressor
- **Dashboard:** Streamlit
- **Development Environment:** Jupyter Notebook, VS Code
- **Version Control:** Git and GitHub

## Dataset

The project uses the **Online Retail II** dataset from the UCI Machine Learning Repository.

The dataset contains historical transactions from a UK-based online retail business.

Dataset source: [UCI Machine Learning Repository – Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii)

The original Excel dataset is not included in this repository. Download it and place it inside the `data` folder as:

`online_retail_II.xlsx`

## Project Workflow

1. **Data Understanding:** Explore the dataset, columns, data types, and sales patterns.
2. **Data Cleaning:** Handle missing values, duplicates, cancelled transactions, and invalid quantities or prices.
3. **Exploratory Data Analysis:** Analyze product demand and retail sales trends.
4. **Feature Engineering:** Create previous-day demand, 7-day average demand, 30-day average demand, and calendar-based features.
5. **Model Development:** Train a Random Forest Regressor using a chronological training and testing split.
6. **Model Evaluation:** Evaluate predictions using MAE, RMSE, and R², and compare them with a simple baseline.
7. **Dashboard Development:** Build an interactive Streamlit dashboard to explore historical product demand.

## Machine Learning Model

The project uses a **Random Forest Regressor** to predict daily product demand.

The model uses:
- Previous-day demand
- Previous 7-day average demand
- Previous 30-day average demand
- Day, month, and day of the week
- Weekend indicator
- Product identification features

The model is evaluated using:
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R-squared (R²)

## Interactive Dashboard

The Streamlit dashboard provides:
- Product selection
- Total product demand
- Average daily demand
- Number of days analyzed
- Daily demand trend visualization
- Historical demand records

## Project Structure

```text
Retail-Demand-Forecasting/
│
├── app/
│   └── app.py
│
├── data/
│   ├── daily_product_demand.csv
│   ├── final_daily_demand.csv
│   ├── model_comparison.csv
│   └── monthly_sales.csv
│
├── models/
│   ├── random_forest_model.pkl
│   └── model_features.pkl
│
├── notebooks/
│   └── 01_data_understanding.ipynb
│
├── src/
│
├── .gitignore
└── README.md
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/srithanmai/Smart-Retail-Analytics-Demand-Forecasting.git
```

### 2. Navigate to the project folder

```bash
cd Smart-Retail-Analytics-Demand-Forecasting
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

### 4. Activate the virtual environment

For macOS/Linux:

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install pandas numpy matplotlib seaborn scikit-learn plotly streamlit jupyter openpyxl joblib
```

### 6. Run the Streamlit dashboard

```bash
streamlit run app/app.py
```

The dashboard will open in your browser.

## Future Improvements

- Add interactive future-demand forecasting.
- Compare multiple machine learning algorithms.
- Improve prediction accuracy through hyperparameter tuning.
- Add more product and customer-level analytics.
- Deploy the dashboard online.

## Author

**Srithanmai Saragandla**

MSc Data and Knowledge Engineering Student

Otto von Guericke University Magdeburg, Germany

---
## Live Demo

Try the deployed application here:

[Smart Retail Analytics & Demand Forecasting](https://smart-retail-analytics-demand-forecasting-exak5sgignzn6f5ubour.streamlit.app/)  


*This project was developed as a practical application of data analytics, machine learning, and interactive data visualization.*