# ☕ Coffee Futures Pricing & Stochastic Risk Engine (Citi Bank MQA)

A quantitative finance framework designed to model commodity price dynamics in highly volatile markets. Focusing on coffee futures, this project utilizes stochastic Monte Carlo simulations and time-varying volatility models (GARCH) to forecast future price trajectories, quantify tail risks (VaR/CVaR), and generate probability-weighted algorithmic trading signals.

---

## 🔗 Live Demo
Deploy and test the live application here: https://bigjoe401-coffee-futures-pricing-stochastic-risk-eng-app-qfe3ss.streamlit.app/

## Dashboard

Access the application dashboard using the link below:

🔗 **Dashboard:** `http://coffeefutures.netlify.app`

The dashboard provides a centralized interface for monitoring activities, viewing analytics, managing records, and accessing key features of the system.

### Features

* Real-time data visualization
* User and resource management
* Performance metrics and reporting
* Easy navigation and responsive design

> **Note:** Ensure you have the appropriate permissions or credentials to access the dashboard.


# 🚀 Features

* 📈 **Volatility Clustering Analysis:** Implements a `GARCH(1,1)` model to capture market turbulence and sudden supply shocks, moving beyond static variance assumptions.
* 🎲 **Monte Carlo Simulation Engine:** Runs 10,000 parallel future trajectories using Geometric Brownian Motion (GBM) to forecast price distributions over a 252-day trading horizon.
* 🚨 **Advanced Risk Metrics:** Computes 95% Value at Risk (VaR) and Conditional Value at Risk (CVaR / Expected Shortfall) to explicitly quantify fat-tailed downside risks.
* ⚡ **Scenario Stress Testing:** Evaluates market behavior under custom structural shifts, including *High Volatility*, *Supply Shocks*, and *Demand Spikes*.
* ⚖️ **Algorithmic Signal Generator:** Derives automated trading signals (e.g., `STRONG BUY`, `HOLD`, `STRONG SELL`) by comparing the model-implied fair value (discounted expected price) against current spot prices, weighted by upside probabilities.

---

# 🧠 Tech Stack

* **Quantitative Modeling:** Python, SciPy, Arch (GARCH)
* **Data Engineering & Manipulation:** Pandas, NumPy
* **Financial Time-Series Analysis:** `yfinance` (assumed source), Historical Daily Returns
* **Data Visualization:** Matplotlib (Distribution Histograms, Simulation Clouds)

---

# 📂 Project Structure

```bash
Commodity_Risk_Engine/
│
├── data/
│   ├── data.csv                 # Raw historical coffee futures prices
│   └── Quant_Cleaned_Data.csv   # Preprocessed and localized data outputs
│
├── Citi_Bank_MQA.ipynb          # Core quantitative research, GARCH fitting, and Monte Carlo engine
├── app.py                       # Operational Trading Interface / Dashboard Analytics
├── utils.py                     # Financial math helpers, metrics, and simulation logic
├── requirements.txt             # Production runtime dependencies
└── README.md                    # Project Documentation