# 🏠 House Price Prediction – Regression Model Comparison

A collaborative Python-based data analysis project that investigates how property size and property age influence house prices. The project implements and compares **Linear, Quadratic, and Exponential Regression** models to identify the best-fitting mathematical model for housing price prediction.

## 📌 Project Overview

This project was developed as part of an academic team project at Sirindhorn International Institute of Technology (SIIT), Thammasat University.

The objective is to investigate the relationship between housing characteristics and property prices through mathematical modeling, regression analysis, and data visualization.

The project explores two approaches:

- **Single-Predictor Regression:** Analyzing property size and property age independently.
- **Multiple-Predictor Regression:** Combining property size and age to investigate improvements in prediction accuracy.

Three regression techniques are implemented, evaluated, and compared using statistical performance metrics.

## 🎯 Project Objectives

- Analyze how property size and age affect house prices.
- Implement Linear, Quadratic, and Exponential Regression.
- Apply least-squares methods for parameter estimation.
- Evaluate model performance using R², RSS, and RMSE.
- Visualize housing data and regression curves.
- Predict house prices using different regression models.

## 🛠️ Technologies & Tools

| Technology | Application |
|---|---|
| Python | Programming and model implementation |
| NumPy | Numerical computation and least-squares methods |
| Pandas | Data loading and preprocessing |
| Matplotlib | Data visualization |
| SciPy | Nonlinear regression using `curve_fit()` |

## 📊 Dataset

**Source:** [House Pricing Dataset – Kaggle](https://www.kaggle.com/datasets/ghazouanihaythem/house-pricing-dataset)

- Original observations: 1,000
- Original variables: 14
- Selected features: 3
- Observations after cleaning: 921

**Selected Features:**

- `surface_sqm`: Property size (m²)
- `property_age_years`: Property age (years)
- `price_usd`: House price (USD)

The dataset is synthetic and designed to imitate a realistic housing market for educational purposes.

## 🧮 Implemented Regression Models

1. **Linear Regression:** Models a linear relationship between housing characteristics and prices.
2. **Quadratic Regression:** Introduces squared terms and an interaction term to capture nonlinear relationships.
3. **Exponential Regression:** Models exponential relationships between property characteristics and prices.

Each model is evaluated using individual predictors and combined predictors.

## 📈 Model Performance & Results

### Single-Predictor Analysis

| Predictor | Model | R² | RMSE (USD) |
|---|---|---:|---:|
| Size | Linear | 0.82666 | 65,542.31 |
| Size | Quadratic | 0.82779 | 65,328.82 |
| Size | Exponential | 0.78960 | 72,209.67 |
| Age | Linear | 0.09114 | 150,079.27 |
| Age | Quadratic | 0.09143 | 150,055.50 |
| Age | Exponential | 0.09144 | 150,054.24 |

**Key Finding:** Property size is a significantly stronger predictor of house prices than property age.

### Combined-Predictor Analysis

| Model | Parameters | R² | RMSE (USD) |
|---|---:|---:|---:|
| Linear | 3 | 0.85336 | 60,284.12 |
| Quadratic | 6 | **0.85495** | **59,955.98** |
| Exponential | 3 | 0.81002 | 68,616.75 |

**Best-performing model: Quadratic Regression**

The combined quadratic model achieves the highest R² and lowest RMSE. However, its improvement over linear regression is relatively small despite using twice as many parameters. Linear regression remains a reasonable alternative due to its simpler mathematical structure.

## 🔍 House Price Prediction Examples

| Property | Linear | Quadratic | Exponential |
|---|---:|---:|---:|
| 60 m², 5 years | $271,668.08 | $267,889.23 | $277,688.44 |
| 100 m², 20 years | $405,205.11 | $401,680.64 | $379,217.88 |
| 150 m², 40 years | $569,751.93 | $564,663.20 | $556,697.34 |

## 📉 Data Visualization

The project generates four visualizations comparing actual housing data with fitted regression curves.

**1. House Price vs. Property Size (Size Only)**

![House Price vs Property Size](graph_size_only.png)

**2. House Price vs. Property Age (Age Only)**

![House Price vs Property Age](graph_age_only.png)

**3. Combined Models: House Price vs. Property Size**

Property age fixed at 20 years.

![Combined Models Size](graph_combined_size.png)

**4. Combined Models: House Price vs. Property Age**

Property size fixed at 100 m².

![Combined Models Age](graph_combined_age.png)

## 🚀 How to Run

**1. Clone the repository**

```bash
git clone https://github.com/FrancisLahtaw1110/house_price_predicition.git
```

**2. Navigate to the project directory**

```bash
cd house_price_predicition
```

**3. Install dependencies**

```bash
pip install numpy pandas matplotlib scipy
```

**4. Run the Python program**

```bash
python house_price_regression.py
```

Make sure `housing_market_chapter2.csv` is available in the project directory.

## 📁 Project Structure

```text
house_price_predicition/
│
├── house_price_regression.py
├── housing_market_chapter2.csv
├── graph_size_only.png
├── graph_age_only.png
├── graph_combined_size.png
├── graph_combined_age.png
├── Report.pdf
├── presentation_slides.pdf
└── README.md
```

## 💡 Key Learning Outcomes

- Data cleaning and preprocessing using Pandas.
- Numerical computation using NumPy.
- Mathematical regression implementation.
- Least-squares parameter estimation.
- Nonlinear optimization using SciPy.
- Statistical model evaluation.
- Data visualization and interpretation.
- Collaborative problem-solving and technical communication.

## 👥 Project Information

**Project Type:** Academic Team Project

**Institution:** Sirindhorn International Institute of Technology (SIIT), Thammasat University

**Programming Language:** Python

**Project Topic:** Mathematical Modeling and Regression Analysis

**Team Members:** See the project report and presentation for team member information.

---

*Developed collaboratively as an academic project to apply mathematical modeling, regression analysis, and Python programming to housing price prediction.*