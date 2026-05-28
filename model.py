import numpy as np
import pandas as pd

# -----------------------------
# LOAD DATA
# -----------------------------
file_path= r"Users\Joseph\Pictures\Desktop\Data Analysis\Projects\Quant Analysis\Project\Quant_Cleaned_Data"
def load_data(file_path):
    data = pd.read_csv(file_path)

    if "Price" not in data.columns:
        raise ValueError("Dataset must contain a 'Close' column")

    return data


# -----------------------------
# PARAMETER ESTIMATION
# -----------------------------
def estimate_parameters(data):
    prices = data["Price"]

    returns = np.log(prices / prices.shift(1)).dropna()

    mu = returns.mean() * 252
    sigma = returns.std() * np.sqrt(252)
    S0 = prices.iloc[-1]

    return S0, mu, sigma, prices


# -----------------------------
# MONTE CARLO SIMULATION
# -----------------------------
def monte_carlo_simulation(S0, drift, sigma, T, num_simulations=5000, num_steps=252):
    dt = T / num_steps

    price_paths = np.zeros((num_steps, num_simulations))
    price_paths[0] = S0

    for t in range(1, num_steps):
        z = np.random.standard_normal(num_simulations)
        price_paths[t] = price_paths[t-1] * np.exp(
            (drift - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * z
        )

    final_prices = price_paths[-1]
    expected_price = np.mean(final_prices)

    return expected_price, final_prices, price_paths


# -----------------------------
# RISK METRICS
# -----------------------------

def calculate_var_cvar(final_prices, confidence_level=0.95):
    returns = (final_prices - np.mean(final_prices)) / np.mean(final_prices)
    losses = -returns

    var = np.percentile(losses, confidence_level * 100)
    cvar = losses[losses >= var].mean()

    return var, cvar


# -----------------------------
# SCENARIO ADJUSTMENT
# -----------------------------

def apply_scenario(sigma, scenario):
    if scenario == "Supply Shock":
        return sigma * 1.5
    elif scenario == "Demand Spike":
        return sigma * 1.2
    else:
        return sigma

# Backtest Function

def backtest_model(data, T=0.5):
    prices = data["Price"]

    split_index = int(len(prices) * 0.7)

    # Past data (training)
    train_prices = prices[:split_index]

    # Future data (actual outcome)
    test_prices = prices[split_index:]

    # Estimate parameters from past only
    returns = np.log(train_prices / train_prices.shift(1)).dropna()
    mu = returns.mean() * 252
    sigma = returns.std() * np.sqrt(252)
    S0 = train_prices.iloc[-1]

    # Run simulation
    expected_price, final_prices, _ = monte_carlo_simulation(
        S0, mu, sigma, T
    )

    # Actual future price
    actual_price = test_prices.iloc[min(len(test_prices)-1, int(T*252))]

    error = (expected_price - actual_price) / actual_price

    return expected_price, actual_price, error, final_prices