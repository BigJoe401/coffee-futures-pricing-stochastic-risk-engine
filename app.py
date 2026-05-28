import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
from model import backtest_model

from model import (
    load_data,
    estimate_parameters,
    monte_carlo_simulation,
    calculate_var_cvar,
    apply_scenario
)

st.title("☕ Coffee Futures Monte Carlo Simulator (Data-Driven)")

# -----------------------------
# DATA SOURCE
# -----------------------------
st.sidebar.header("Data Source")

data_option = st.sidebar.selectbox(
    "Choose Data Source",
    ["Default (Quant_Cleaned_Data)", "Upload CSV"]
)

if data_option == "Upload CSV":
    uploaded_file = st.sidebar.file_uploader("Upload CSV", type=["csv"])
    if uploaded_file:
        data = pd.read_csv(uploaded_file)
    else:
        st.warning("Please upload a file")
        st.stop()

else:
    file_path = "Quant_Cleaned_Data.csv"
    data = load_data(file_path)

# -----------------------------
# ESTIMATE PARAMETERS
# -----------------------------
S0, mu, sigma, prices = estimate_parameters(data)

# -----------------------------
# USER INPUTS
# -----------------------------
T = st.slider("Time (years)", 0.1, 2.0, 0.5)

scenario = st.selectbox(
    "Scenario",
    ["Base Case", "Supply Shock", "Demand Spike"]
)

sigma_adj = apply_scenario(sigma, scenario)

# -----------------------------
# SHOW DATA INFO
# -----------------------------
st.subheader("📊 Data Summary")
st.write(f"Latest Price (S₀): ${S0:.3f}")
st.write(f"Estimated Drift (μ): {mu:.2%}")
st.write(f"Estimated Volatility (σ): {sigma:.2%}")

# -----------------------------
# RUN SIMULATION
# -----------------------------
if st.button("Run Simulation"):

    expected_price, final_prices, price_paths = monte_carlo_simulation(
        S0, mu, sigma_adj, T
    )

    var, cvar = calculate_var_cvar(final_prices)

    st.subheader("📈 Simulation Results")
    st.write(f"Expected Price: ${expected_price:.3f}")
    st.write(f"VaR (95%): {var:.2%}")
    st.write(f"CVaR (95%): {cvar:.2%}")

    # -----------------------------
    # PRICE PATHS
    # -----------------------------
    fig, ax = plt.subplots()
    ax.plot(price_paths[:, :50])
    ax.set_title("Simulated Price Paths")
    st.pyplot(fig)

    # -----------------------------
    # DISTRIBUTION
    # -----------------------------
    fig2, ax2 = plt.subplots()
    ax2.hist(final_prices, bins=50)
    ax2.set_title("Final Price Distribution")
    st.pyplot(fig2)

if st.button("Run Backtest"):

    expected_price, actual_price, error, final_prices = backtest_model(data, T)

    st.subheader("📊 Backtest Results")

    st.write(f"Predicted Price: ${expected_price:.3f}")
    st.write(f"Actual Price: ${actual_price:.3f}")
    st.write(f"Error: {error:.2%}")

    within_range = np.mean(final_prices >= actual_price)

    st.write(f"Probability actual price was below simulation: {within_range:.2%}")