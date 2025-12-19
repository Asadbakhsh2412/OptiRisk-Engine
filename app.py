import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import yfinance as yf

from pricing import (
    black_scholes_price,
    monte_carlo_price,
    compute_var_cvar
)

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="Option Pricing & Risk Engine",
    layout="wide"
)

st.title("📈 Option Pricing & Risk Engine")
st.caption("Black-Scholes vs Monte Carlo + VaR / CVaR")

# -----------------------------
# Sidebar Inputs
# -----------------------------
st.sidebar.header("Market Inputs")

ticker = st.sidebar.text_input("Stock Ticker", "AAPL")
strike = st.sidebar.number_input("Strike Price", value=100.0)
maturity = st.sidebar.number_input("Time to Maturity (Years)", value=1.0)
rate = st.sidebar.number_input("Risk-Free Rate", value=0.05)
volatility = st.sidebar.slider("Volatility", 0.01, 1.0, 0.2)
option_type = st.sidebar.selectbox("Option Type", ["call", "put"])
simulations = st.sidebar.slider("Monte Carlo Simulations", 1_000, 50_000, 10_000)

# -----------------------------
# Fetch Live Price
# -----------------------------
try:
    stock = yf.Ticker(ticker)
    spot_price = stock.history(period="1d")["Close"].iloc[-1]
    st.metric("📊 Live Stock Price", f"${spot_price:.2f}")
except:
    st.error("Invalid ticker or network issue")
    st.stop()

# -----------------------------
# Pricing Models
# -----------------------------
bs_price = black_scholes_price(
    spot_price, strike, maturity, rate, volatility, option_type
)

mc_price, payoffs = monte_carlo_price(
    spot_price, strike, maturity, rate, volatility, option_type, simulations
)

# -----------------------------
# Results Display
# -----------------------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("📘 Black-Scholes")
    st.metric("Option Price", f"${bs_price:.2f}")

with col2:
    st.subheader("🎲 Monte Carlo")
    st.metric("Option Price", f"${mc_price:.2f}")

# -----------------------------
# Monte Carlo Payoff Distribution
# -----------------------------
st.subheader("🎯 Monte Carlo Payoff Distribution")

fig1, ax1 = plt.subplots()
ax1.hist(payoffs, bins=50)
ax1.set_xlabel("Payoff")
ax1.set_ylabel("Frequency")
st.pyplot(fig1)

# -----------------------------
# PnL Calculation
# -----------------------------
pnl = np.exp(-rate * maturity) * payoffs - mc_price

# -----------------------------
# VaR / CVaR
# -----------------------------
var_95, cvar_95 = compute_var_cvar(pnl, alpha=0.95)
var_99, cvar_99 = compute_var_cvar(pnl, alpha=0.99)

st.subheader("📉 Risk Metrics (Monte Carlo)")

c1, c2 = st.columns(2)

with c1:
    st.metric("VaR 95%", f"${var_95:.2f}")
    st.metric("CVaR 95%", f"${cvar_95:.2f}")

with c2:
    st.metric("VaR 99%", f"${var_99:.2f}")
    st.metric("CVaR 99%", f"${cvar_99:.2f}")

# -----------------------------
# PnL Distribution Plot
# -----------------------------
st.subheader("📊 PnL Distribution")

fig2, ax2 = plt.subplots()
ax2.hist(pnl, bins=60)
ax2.axvline(-var_95, linestyle="--", label="VaR 95%")
ax2.axvline(-var_99, linestyle="--", label="VaR 99%")
ax2.legend()
ax2.set_xlabel("PnL")
ax2.set_ylabel("Frequency")
st.pyplot(fig2)
