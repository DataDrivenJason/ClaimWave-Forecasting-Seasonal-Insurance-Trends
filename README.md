# 🩺 Healthcare Insurance Risk Forecasting
## Overview
This project develops a probabilistic forecasting model to quantify the financial exposure of a health insurance provider during an influenza season. Using a synthetic healthcare claims dataset, the notebook demonstrates how to forecast future claim costs and assess uncertainty through Monte Carlo simulation and statistical modeling

# 🎯 Objectives
+ Identify top healthcare cost drivers.

+ Forecast monthly and specialty-specific claim costs over the next 2–3 years.

+ Quantify flu-season uncertainty using Monte Carlo simulation (best vs. worst-case scenarios).

+ Support strategic pricing and resource planning for insurers.

# ⚙️ Methodology
## 1. Exploratory Data Analysis

+ Examined trends by specialty, region, and age group.

+ Created visualizations for claim distributions, readmission probabilities, and seasonal patterns.

+ Identified that Oncology is the highest-cost specialty, while Cardiology has the highest claim volume.

## 2. Forecasting with Linear Regression

+ Monthly claim totals were modeled using Ordinary Least Squares (OLS) linear regression to capture long-term and seasonal effects.

+ Model diagnostics included residual plots, Q–Q plots, and actual vs. predicted comparisons to assess goodness of fit.

## 3. Probabilistic Modeling

+ Residual variation modeled using a Student’s t-distribution to capture heavy-tailed risks.

+ Flu-season deviations modeled with a LogNormal distribution, estimating a “season severity multiplier.”

## 4. Monte Carlo Simulation

+ Simulated 10,000 flu-season scenarios to forecast potential cost outcomes.

+ Each scenario incorporates mild and severe influenza seasons with different probabilities.

+ Key metrics include median, best-case (p5), and worst-case (p95) outcomes.


# 📊 Key Results

| Metric               | Value (€) | Description                              |
| :------------------- | --------: | :--------------------------------------- |
| **Best Case (p5)**   |    ~1.63M | Mild flu season                          |
| **Median (p50)**     |    ~1.86M | Baseline expectation                     |
| **Worst Case (p95)** |    ~2.81M | Severe flu season                        |
| **P(cost > €2.48M)** |       34% | Probability of exceeding last-year costs |

+ In a severe flu season, total claims could rise by up to 40%.

+ The model provides insurers with quantitative insight for capital allocation and pricing strategy.

# How to run 
### 1. Clone this repositior 
```
git clone https://github.com/<your-username>/Healthcare_insurance_notebook.git
 cd Healthcare_insurance_notebook
```
### 2. Install dependencies
```
pip install -r requirements.txt
```
### 3. Run the notebook
```
jupyter notebook Healthcare_insurance_notebook.ipynb
```




#  📚 Author
Jason McGrath
- email: jasonmcgrathbusiness@gmail.com
- UCD: MSc: Economics and Data Analytics











