# 🏦 Bank Customer Churn Prediction & Analytics

### Turning Customer Data into Predictive Insights with Machine Learning & Power BI

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Machine-Learning-orange?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Scikit--Learn-Modeling-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" />
  <img src="https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?style=for-the-badge&logo=powerbi&logoColor=black" />
  <img src="https://img.shields.io/badge/Google%20Colab-Development-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white" />
</p>

## 📌 Project Overview

Customer retention is an important factor in the banking industry. Losing existing customers can affect business growth, profitability, and long-term customer relationships.

This project presents an **End-to-End Bank Customer Churn Prediction System** that combines Machine Learning and Business Intelligence to predict customer churn and explore the factors influencing customer behaviour.

Using Python and Logistic Regression, the system predicts whether a customer is likely to leave the bank. The data is then integrated with Google Sheets and connected to Power BI to create interactive visualizations and meaningful business insights.

## 🎯 Project Objectives

- Predict customer churn using Machine Learning.
- Understand customer behaviour through data analysis.
- Identify factors associated with customer churn.
- Evaluate the performance of the prediction model.
- Integrate Python-generated data with Google Sheets.
- Develop an interactive Power BI dashboard.
- Support data-driven customer retention strategies.

## 🔄 End-to-End Project Architecture

```text
        CUSTOMER DATASET
               |
               ▼
      PYTHON – GOOGLE COLAB
               |
               ▼
      DATA GENERATION & PREPARATION
               |
               ▼
        MACHINE LEARNING
        Logistic Regression
               |
               ▼
       CUSTOMER CHURN PREDICTION
               |
               ▼
        MODEL EVALUATION
               |
               ▼
       GOOGLE SHEETS INTEGRATION
          (GSpread API)
               |
               ▼
           POWER BI
       INTERACTIVE DASHBOARD
               |
               ▼
       BUSINESS INSIGHTS
```

## 📊 Dataset Description

A synthetic dataset containing **10,000 bank customer records** was generated using NumPy and Pandas.

| Feature | Description |
|---|---|
| CustomerID | Unique customer identifier |
| Gender | Customer gender |
| Age | Customer age |
| City | Customer location |
| CreditScore | Customer credit score |
| TenureYears | Years associated with the bank |
| Balance | Account balance |
| NumProducts | Number of banking products |
| IsActiveMember | Customer activity status |
| Complaints | Number of complaints |
| SatisfactionScore | Customer satisfaction rating |
| Churned | Target variable (0 or 1) |

**Target Variable:**
- `0` – Customer retained.
- `1` – Customer churned.

*Note: The dataset is synthetically generated for educational and project demonstration purposes.*

## ⚙️ Technical Approach & Implementation

### 1. Data Generation & Preparation
- Generated 10,000 synthetic customer records.
- Created customer attributes using NumPy.
- Structured and managed data using Pandas.
- Generated churn labels based on simulated customer behaviour.

### 2. Machine Learning Model

Implemented **Logistic Regression** using Scikit-learn for binary classification.

The model identifies whether a customer is likely to stay with or leave the bank based on the available customer attributes.

### 3. Model Evaluation

Evaluated the model using the following performance metrics:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC
- Confusion Matrix

### 4. Feature Analysis

Visualized Logistic Regression coefficients using Matplotlib to understand how different customer attributes influence the model's churn predictions.

### 5. Google Sheets Integration

Integrated Google Colab with Google Sheets using:
- Google Authentication
- GSpread
- Google Sheets API

Uploaded the customer dataset to Google Sheets and generated a CSV export link for Power BI connectivity.

### 6. Power BI Dashboard

Connected Google Sheets to Power BI through the Web data source to transform the data into interactive visual insights.

The dashboard helps explore customer churn patterns and analyze customer-related factors.

## 🛠️ Technology Stack

| Technology | Application |
|---|---|
| Python | Programming and model development |
| Google Colab | Development environment |
| NumPy | Synthetic data generation |
| Pandas | Data manipulation |
| Scikit-learn | Machine Learning |
| Logistic Regression | Churn classification |
| Matplotlib | Data visualization |
| Google Sheets | Cloud-based data storage |
| GSpread | Python–Google Sheets integration |
| Power BI | Interactive dashboard |

## 📁 Project Structure

```text
Bank-Customer-Churn-Prediction/
│
├── bank_customer_churn.csv
│
├── Bank_Customer_Churn_Prediction.ipynb
│
├── dashboard/
│   └── Bank_Churn_Dashboard.pbix
│
├── images/
│   └── dashboard_preview.png
│
└── README.md
```

*Adjust the filenames and folders to match your actual GitHub repository.*

## 🚀 Key Learning Outcomes

- Understanding the end-to-end Machine Learning lifecycle.
- Generating and preparing synthetic datasets.
- Implementing Logistic Regression for classification.
- Evaluating model performance using multiple metrics.
- Interpreting model coefficients.
- Integrating Python with Google Sheets.
- Connecting external data sources to Power BI.
- Building interactive business intelligence dashboards.
- Translating predictive outputs into business insights.

## 💼 Business Applications

This project demonstrates how predictive analytics can help banking organizations:

- Identify customers who may be at risk of leaving.
- Understand customer behaviour and churn patterns.
- Recognize factors associated with customer dissatisfaction.
- Explore customer segments for retention analysis.
- Support informed, data-driven business decisions.

## 🔮 Future Enhancements

- Experiment with Random Forest, Decision Tree, and XGBoost models.
- Perform hyperparameter tuning.
- Improve feature engineering and model interpretation.
- Develop automated data refresh workflows.
- Integrate real-time prediction capabilities.
- Build customer-specific retention recommendations.

## 👩‍💻 Project Focus

**Domain:** Banking & Financial Analytics

**Project Type:** End-to-End Machine Learning & Business Intelligence

**Model:** Logistic Regression

**Dataset:** 10,000 Synthetic Customer Records

**Core Objective:** Predict customer churn and transform analytical results into actionable business insights.

---

⭐ If you find this project interesting, feel free to explore the repository and share your feedback!

**Learn • Build • Analyze • Innovate 🚀**
