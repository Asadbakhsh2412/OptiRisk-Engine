# QuantRiskLab 📊  
### Option Pricing & Market Risk Engine

QuantRiskLab is an interactive **option pricing and risk analysis engine** that combines analytical and simulation-based models to price European options and quantify tail risk using Monte Carlo methods.

The application is built using **Python and Streamlit**, integrates **live market data**, and computes industry-standard risk metrics such as **VaR and CVaR**.

---

## 🔍 Features

- 📈 **Live stock price fetching**
- 📘 **Black-Scholes analytical pricing**
- 🎲 **Monte Carlo option pricing**
- 📊 **Payoff & PnL distribution visualization**
- 📉 **Value at Risk (VaR)** at 95% and 99%
- 🔥 **Conditional VaR (CVaR / Expected Shortfall)**
- 🖥️ Interactive dashboard built with Streamlit

---

## 🧠 Models & Concepts Used

### 1. Black-Scholes Model
- Closed-form solution for European options
- Assumes log-normal price distribution
- Risk-neutral valuation framework

### 2. Monte Carlo Simulation
- Simulates terminal stock prices under Geometric Brownian Motion
- Estimates option price numerically
- Generates full payoff and PnL distributions

### 3. Risk Metrics
- **VaR (Value at Risk):** Maximum expected loss at a given confidence level  
- **CVaR (Expected Shortfall):** Average loss beyond VaR, capturing tail risk

---

## 🛠️ Tech Stack

- **Python**
- **Streamlit**
- **NumPy**
- **SciPy**
- **Matplotlib**
- **yfinance**

---

## 📁 Project Structure

```text
QuantRiskLab/
│
├── app.py              # Streamlit application
├── pricing.py          # Pricing & risk models
├── requirements.txt    # Dependencies
├── README.md
└── .gitignore
