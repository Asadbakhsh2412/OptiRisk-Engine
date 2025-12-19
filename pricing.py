import numpy as np
from scipy.stats import norm

# -----------------------------
# Black-Scholes Pricing
# -----------------------------
def black_scholes_price(S, K, T, r, sigma, option="call"):
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)

    if option == "call":
        return S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    else:
        return K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)


# -----------------------------
# Monte Carlo Pricing
# -----------------------------
def monte_carlo_price(S, K, T, r, sigma, option="call", simulations=10000):
    Z = np.random.standard_normal(simulations)
    ST = S * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * Z)

    if option == "call":
        payoff = np.maximum(ST - K, 0)
    else:
        payoff = np.maximum(K - ST, 0)

    discounted_price = np.exp(-r * T) * payoff.mean()
    return discounted_price, payoff


# -----------------------------
# VaR / CVaR
# -----------------------------
def compute_var_cvar(pnl, alpha=0.95):
    var = -np.percentile(pnl, (1 - alpha) * 100)
    cvar = -pnl[pnl <= -var].mean()
    return var, cvar
