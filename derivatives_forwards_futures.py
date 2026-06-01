import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from scipy.stats import norm
import random

st.set_page_config(
    page_title="Derivatives Lab — Forwards & Futures",
    page_icon="📉",
    layout="wide"
)

def pct(x, d=4): return f"{round(x, d)}%"
def currency(x): return f"₹{x:,.2f}"

st.title("📉 Experiential Learning Lab: Financial Derivatives — Forwards & Futures")

st.markdown("""
Welcome to the **Forwards & Futures Learning Platform**.

This app covers every major concept in forward and futures markets:

- Introduction to Derivatives
- Forward Contracts — Mechanics & Pricing
- Futures Contracts — Mechanics & Pricing
- Cost of Carry Model
- Basis & Convergence
- Hedging with Futures
- Speculation with Futures
- Arbitrage with Futures
- Stock Index Futures
- Currency Futures & Forwards
- Commodity Futures
- Interest Rate Futures
- Marking to Market & Margin
- Rolling a Hedge
- Cross Hedge & Hedge Ratio
- Beta Hedging (Stock Portfolio)
- Duration Hedging (Bond Portfolio)
- Backwardation & Contango
- Forwards vs Futures Comparison
- Indian Derivatives Market (NSE/BSE)

through:

✅ Interactive calculators
✅ Step-by-step solvers
✅ Real Indian market examples
✅ Payoff diagrams
✅ Quiz engine
✅ Formula cheat sheet
✅ Common mistakes
✅ Case-based learning
""")

menu = st.sidebar.radio("Choose Module", [
    "Introduction to Derivatives",
    "Forward Contracts",
    "Forward Pricing — Cost of Carry",
    "Futures Contracts",
    "Futures Pricing",
    "Basis & Convergence",
    "Marking to Market & Margins",
    "Payoff Diagrams",
    "Hedging with Futures",
    "Cross Hedge & Hedge Ratio",
    "Beta Hedging (Equity Portfolio)",
    "Duration Hedging (Bond Portfolio)",
    "Speculation with Futures",
    "Arbitrage with Futures",
    "Stock Index Futures",
    "Currency Forwards & Futures",
    "Commodity Futures",
    "Interest Rate Futures",
    "Backwardation vs Contango",
    "Forwards vs Futures",
    "Indian Derivatives Market",
    "Step-by-Step Solver",
    "AI Hint System",
    "Quiz Engine",
    "Excel Formula Trainer",
    "Formula Cheat Sheet",
    "Common Student Mistakes",
    "Advanced Quiz Bank",
    "Progress Tracker",
    "Case-Based Learning",
])

# =========================================================
if menu == "Introduction to Derivatives":
    st.header("📘 Introduction to Derivatives")
    st.markdown("""
## What is a Derivative?

A **derivative** is a financial contract whose value is **derived from** an underlying asset.

| Underlying Asset | Examples |
|---|---|
| Equity | Nifty 50 futures, individual stock futures |
| Currency | USD/INR forwards, EUR/INR futures |
| Commodity | Gold futures, crude oil futures, wheat futures |
| Interest Rate | T-Bill futures, bond futures |
| Index | Nifty, Bank Nifty, Sensex futures |

---

## Types of Derivatives

| Type | Definition | Exchange Traded? |
|---|---|---|
| **Forward** | Private bilateral contract to buy/sell at future date at agreed price | No (OTC) |
| **Futures** | Standardised forward contract traded on exchange | Yes |
| **Options** | Right (not obligation) to buy/sell | Yes + OTC |
| **Swaps** | Exchange of cash flows | No (OTC) |

---

## Why Use Derivatives?
""")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("""
**Hedging**
- Reduce/eliminate price risk
- Lock in a known price
- Airlines hedge jet fuel
- Exporters hedge USD/INR
        """)
    with col2:
        st.warning("""
**Speculation**
- Profit from price movements
- Leverage amplifies gains/losses
- No ownership of underlying
- Higher risk, higher reward
        """)
    with col3:
        st.success("""
**Arbitrage**
- Risk-free profit from mispricing
- Ensures market efficiency
- Cash & carry arbitrage
- Reverse cash & carry
        """)

    st.markdown("""
---
## Key Terminology

| Term | Meaning |
|---|---|
| **Long position** | Agreed to BUY the underlying in the future |
| **Short position** | Agreed to SELL the underlying in the future |
| **Delivery date / Expiry** | Date when contract settles |
| **Spot price (S₀)** | Current market price of underlying |
| **Forward/Futures price (F₀)** | Agreed price for future delivery |
| **Payoff** | Profit or loss at expiration |
| **Underlying** | Asset on which derivative is based |

---
## Indian Derivatives Market (NSE)

- India launched exchange-traded derivatives in **2000 (Sensex futures)**
- NSE is world's **largest** derivatives exchange by contract volume (2022–24)
- Products: Index futures/options, Stock futures/options, Currency, Commodity
- Regulator: **SEBI** (Securities and Exchange Board of India)
- Lot size: Nifty 50 futures = 25 units per contract
""")

# =========================================================
elif menu == "Forward Contracts":
    st.header("📋 Forward Contracts — Mechanics & Structure")
    st.markdown("""
## What is a Forward Contract?

A **forward contract** is a private agreement between two parties to buy/sell
an asset at a **specified price** on a **specified future date**.

## Key Features

| Feature | Detail |
|---|---|
| **Traded on** | Over-the-counter (OTC) — not exchange |
| **Standardisation** | None — fully customisable |
| **Counterparty risk** | High — no clearing house |
| **Marking to market** | No — settled only at expiry |
| **Margin requirement** | None (usually) |
| **Liquidity** | Low — hard to exit early |
| **Default risk** | Yes — either party can default |

## Payoff at Expiry

**Long Forward (Buyer):**
$$\\text{Payoff} = S_T - F_0$$

**Short Forward (Seller):**
$$\\text{Payoff} = F_0 - S_T$$

Where:
- **S_T** = Spot price at expiry
- **F_0** = Agreed forward price
""")

    st.subheader("🔢 Forward Payoff Calculator")

    col1, col2, col3 = st.columns(3)
    with col1:
        f0 = st.number_input("Forward Price F₀ (₹)", value=1050.0)
    with col2:
        st.markdown("**At expiry:**")
    with col3:
        position = st.radio("Position", ["Long (Buyer)", "Short (Seller)"])

    st.markdown("**Payoff at different spot prices:**")
    spot_range = np.arange(f0 * 0.7, f0 * 1.3, f0 * 0.02)
    if position == "Long (Buyer)":
        payoffs = spot_range - f0
    else:
        payoffs = f0 - spot_range

    df_payoff = pd.DataFrame({
        "Spot Price ST (₹)": [round(s, 2) for s in spot_range],
        "Payoff (₹)": [round(p, 2) for p in payoffs],
    })

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=spot_range, y=payoffs, mode='lines',
        line=dict(color='#174EA6', width=3),
        name=f'{position} Payoff'
    ))
    fig.add_hline(y=0, line_dash="dash", line_color="black")
    fig.add_vline(x=f0, line_dash="dot", line_color="red",
                  annotation_text=f"F₀ = ₹{f0}")
    fig.update_layout(
        title=f"Forward Payoff — {position}",
        xaxis_title="Spot Price at Expiry ST (₹)",
        yaxis_title="Payoff (₹)",
        height=400
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### 🏢 Real Indian Example — USD/INR Forward")
    st.info("""
**Situation:** An Indian IT exporter expects to receive USD 1 million in 3 months.

- Current USD/INR spot: ₹83.50
- 3-month forward rate offered by bank: ₹84.20

**Decision:** Enter a **short forward** (agree to sell USD at ₹84.20 in 3 months).

**Outcome if INR appreciates to ₹82.00:**
- Market rate: ₹82.00 × 10L = ₹8.2 Cr
- Forward rate: ₹84.20 × 10L = ₹8.42 Cr
- **Gain from hedge: ₹22 Lakhs**

**Outcome if INR depreciates to ₹86.00:**
- Market rate: ₹86.00 × 10L = ₹8.6 Cr
- Forward rate: ₹84.20 × 10L = ₹8.42 Cr
- **Opportunity cost: ₹18 Lakhs** (but currency risk eliminated)
""")

# =========================================================
elif menu == "Forward Pricing — Cost of Carry":
    st.header("💰 Forward Pricing — Cost of Carry Model")
    st.markdown("""
## Cost of Carry Model

The fair forward price reflects the cost of **buying the underlying today and
carrying it to the delivery date**.

## Formulas

### No Income Asset (Gold, Currency without interest):
$$F_0 = S_0 \\times e^{rT} \\approx S_0 \\times (1 + r)^T$$

### Asset with Known Cash Income (Dividend-paying stock, Coupon bond):
$$F_0 = (S_0 - I) \\times e^{rT}$$

Where **I** = PV of income during contract life

### Asset with Known Yield (Stock index, currency):
$$F_0 = S_0 \\times e^{(r-q)T}$$

Where **q** = dividend yield / foreign risk-free rate

### Commodity with Storage Cost:
$$F_0 = (S_0 + U) \\times e^{rT}$$

Where **U** = PV of storage costs
""")

    col1, col2 = st.columns(2)
    with col1:
        s0 = st.number_input("Spot Price S₀ (₹)", value=1000.0)
        r = st.number_input("Risk-free Rate r (% per annum)", value=7.0)
        T = st.number_input("Time to Maturity T (years)", value=0.25,
                            help="e.g. 0.25 = 3 months")
        asset_type = st.selectbox("Asset Type", [
            "No Income (Gold, Currency)",
            "Known Dividend (Stock)",
            "Dividend Yield (Index)",
            "Commodity (with Storage)"
        ])
    with col2:
        if asset_type == "Known Dividend (Stock)":
            income = st.number_input("PV of Dividends I (₹)", value=20.0)
            F0 = (s0 - income) * np.exp(r/100 * T)
        elif asset_type == "Dividend Yield (Index)":
            q = st.number_input("Dividend Yield q (% per annum)", value=1.5)
            F0 = s0 * np.exp((r/100 - q/100) * T)
        elif asset_type == "Commodity (with Storage)":
            storage = st.number_input("PV of Storage Cost U (₹)", value=15.0)
            F0 = (s0 + storage) * np.exp(r/100 * T)
        else:
            F0 = s0 * np.exp(r/100 * T)
            income = 0

        F0_simple = s0 * (1 + r/100 * T)  # Simple interest approximation

    col1, col2 = st.columns(2)
    col1.metric("Fair Forward Price (Continuous)", f"₹{round(F0, 4)}")
    col2.metric("Fair Forward Price (Simple)", f"₹{round(F0_simple, 4)}")

    st.success(f"""
**Cost of Carry = F₀ - S₀ = ₹{round(F0-s0, 4)}**

This represents the net financing cost of holding the asset for {T} years at {r}% rate.
""")

    # Show how F0 changes with time
    t_range = np.arange(0, 1.1, 0.05)
    if asset_type == "Dividend Yield (Index)":
        f_range = [s0 * np.exp((r/100 - q/100) * t) for t in t_range]
    elif asset_type == "Known Dividend (Stock)":
        f_range = [(s0 - income) * np.exp(r/100 * t) for t in t_range]
    elif asset_type == "Commodity (with Storage)":
        f_range = [(s0 + storage) * np.exp(r/100 * t) for t in t_range]
    else:
        f_range = [s0 * np.exp(r/100 * t) for t in t_range]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=t_range, y=f_range, mode='lines',
                             name='Forward Price', line=dict(color='#174EA6', width=2)))
    fig.add_hline(y=s0, line_dash="dash", line_color="red",
                  annotation_text=f"Spot S₀ = ₹{s0}")
    fig.add_vline(x=T, line_dash="dot", line_color="green",
                  annotation_text=f"T={T}yr, F₀=₹{round(F0,2)}")
    fig.update_layout(title="Forward Price vs Time to Maturity",
                      xaxis_title="Time (Years)", yaxis_title="Forward Price (₹)")
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Step-by-Step Derivation")
    st.info("""
**Why F₀ = S₀ × e^(rT)?**

**Strategy A:** Enter a long forward at F₀ (costs nothing today)

**Strategy B:** Borrow S₀ at risk-free rate r, buy the asset today

At expiry T:
- Strategy B value = S_T (asset value) - S₀ × e^(rT) (loan repayment)
- Strategy A value = S_T - F₀

By no-arbitrage: Both must give same payoff → **F₀ = S₀ × e^(rT)**
""")

# =========================================================
elif menu == "Futures Contracts":
    st.header("📊 Futures Contracts — Mechanics & Structure")
    st.markdown("""
## What is a Futures Contract?

A **futures contract** is a standardised forward contract traded on an organised exchange
with a clearing house guaranteeing performance.

## Key Features of Futures

| Feature | Futures | Forward |
|---|---|---|
| Traded on | Exchange (NSE, BSE, MCX) | OTC (banks) |
| Standardised | ✅ Yes (lot size, expiry) | ❌ No |
| Clearing house | ✅ NSCCL/ICCL guarantees | ❌ Counterparty risk |
| Marking to market | ✅ Daily settlement | ❌ Only at expiry |
| Margin required | ✅ Yes (initial + variation) | ❌ Usually no |
| Liquidity | ✅ High | ❌ Low |
| Default risk | Very low (clearing house) | Higher |
| Physical delivery | Rare (cash-settled mostly) | Often physical |
| Early exit | Easy (offset in market) | Difficult |

## Futures Terminology

| Term | Meaning |
|---|---|
| **Lot Size** | Minimum tradeable quantity (e.g., Nifty = 25 units) |
| **Initial Margin** | Deposit required to open position |
| **Maintenance Margin** | Minimum margin level; fall below triggers margin call |
| **Variation Margin** | Daily gain/loss credited/debited to margin account |
| **Open Interest** | Total outstanding contracts not yet settled |
| **Rollover** | Closing near-month and opening far-month position |
| **Expiry** | Last Thursday of the month (NSE index futures) |
""")

    st.subheader("📋 NSE Futures Contract Specifications")
    nse_specs = pd.DataFrame({
        "Contract": ["Nifty 50 Futures", "Bank Nifty Futures", "TCS Futures", "USD/INR Futures", "Gold Futures (MCX)"],
        "Lot Size": [25, 15, 150, 1000, 100],
        "Unit": ["Units", "Units", "Shares", "USD", "Grams"],
        "Expiry": ["Last Thu of month", "Last Thu of month", "Last Thu of month", "Last working day", "5th of expiry month"],
        "Settlement": ["Cash", "Cash", "Cash", "Cash", "Cash"],
        "Margin (approx)": ["~9%", "~10%", "~15%", "~2%", "~5%"]
    })
    st.table(nse_specs)

    st.subheader("🔢 Futures Contract Value Calculator")
    col1, col2, col3 = st.columns(3)
    with col1:
        futures_price = st.number_input("Futures Price (₹)", value=22500.0)
        lot_size = st.number_input("Lot Size", value=25.0)
    with col2:
        num_lots = st.number_input("Number of Lots", value=2.0)
        margin_pct = st.number_input("Initial Margin (%)", value=9.0)
    with col3:
        st.markdown("**Contract Value:**")

    contract_value = futures_price * lot_size * num_lots
    margin_required = contract_value * margin_pct / 100
    leverage = contract_value / margin_required

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Contract Value", currency(contract_value))
    col2.metric("Margin Required", currency(margin_required))
    col3.metric("Leverage (x)", round(leverage, 2))

    st.info(f"""
With ₹{currency(margin_required)} margin, you control ₹{currency(contract_value)} worth of Nifty.
**Leverage = {round(leverage,2)}x** — A 1% move in Nifty = {round(leverage,2)}% return on margin.
""")

# =========================================================
elif menu == "Futures Pricing":
    st.header("📊 Futures Pricing — Cost of Carry")
    st.markdown("""
## Futures Pricing Formula

Futures pricing uses the same **cost of carry** framework as forwards.

For an index/stock:
$$F_0 = S_0 \\times e^{(r-q)T}$$

**Simple approximation:**
$$F_0 = S_0 \\times (1 + (r-d) \\times T)$$

Where:
- **r** = Risk-free rate
- **d** = Dividend yield
- **T** = Time to expiry (fraction of year)
""")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        s0_fut = st.number_input("Spot Price S₀", value=22000.0)
    with col2:
        r_fut = st.number_input("Risk-free Rate r (%)", value=7.0)
    with col3:
        d_fut = st.number_input("Dividend Yield d (%)", value=1.5)
    with col4:
        T_fut = st.number_input("Days to Expiry", value=30.0)
        T_yr = T_fut / 365

    F0_fut = s0_fut * np.exp((r_fut/100 - d_fut/100) * T_yr)
    F0_simple_fut = s0_fut * (1 + (r_fut/100 - d_fut/100) * T_yr)

    col1, col2, col3 = st.columns(3)
    col1.metric("Fair Futures Price (Continuous)", round(F0_fut, 2))
    col2.metric("Fair Futures Price (Simple)", round(F0_simple_fut, 2))
    col3.metric("Cost of Carry", round(F0_fut - s0_fut, 2))

    # Actual vs fair
    actual_futures = st.number_input("Actual Market Futures Price", value=22100.0)
    basis = actual_futures - s0_fut
    mispricing = actual_futures - F0_fut

    col1, col2, col3 = st.columns(3)
    col1.metric("Basis (Actual Futures - Spot)", round(basis, 2))
    col2.metric("Mispricing (Actual - Fair)", round(mispricing, 2))

    if mispricing > 5:
        st.warning(f"⚠️ Futures OVERPRICED by {round(mispricing,2)} — Cash & Carry Arbitrage opportunity!")
        st.info("""
**Cash & Carry Arbitrage:**
1. Borrow money at risk-free rate
2. Buy underlying in spot market
3. Short (sell) futures at overpriced level
4. At expiry: deliver underlying, repay loan, keep profit
""")
    elif mispricing < -5:
        st.warning(f"⚠️ Futures UNDERPRICED by {round(abs(mispricing),2)} — Reverse Cash & Carry Arbitrage!")
        st.info("""
**Reverse Cash & Carry:**
1. Short sell underlying in spot market
2. Invest proceeds at risk-free rate
3. Long (buy) futures at underpriced level
4. At expiry: take delivery using futures, return borrowed shares
""")
    else:
        st.success("✅ Futures fairly priced — no arbitrage opportunity")

# =========================================================
elif menu == "Basis & Convergence":
    st.header("📐 Basis & Convergence")
    st.markdown("""
## What is Basis?

$$\\text{Basis} = \\text{Spot Price} - \\text{Futures Price}$$

or sometimes defined as:

$$\\text{Basis} = \\text{Futures Price} - \\text{Spot Price}$$

**Note:** Different conventions exist. In India, basis = Futures − Spot is common.

## Key Properties of Basis

| Property | Explanation |
|---|---|
| **Convergence** | As expiry approaches, Basis → 0 (futures price → spot price) |
| **Normal basis** | Futures > Spot (Contango) → positive basis when F > S |
| **Inverted basis** | Futures < Spot (Backwardation) → negative basis |
| **Basis risk** | Risk that basis changes unexpectedly — affects hedge effectiveness |
| **Perfect hedge** | Basis risk = zero (theoretical) |

## Why Basis Converges to Zero

At expiry T:
- Any divergence creates risk-free arbitrage
- Arbitrageurs force F_T = S_T at expiry
""")

    col1, col2 = st.columns(2)
    with col1:
        s0_basis = st.number_input("Current Spot Price", value=22000.0)
        f0_basis = st.number_input("Current Futures Price", value=22150.0)
        days_left = st.number_input("Days to Expiry", value=30.0)
    with col2:
        st.markdown("**Basis Analysis:**")

    basis_now = f0_basis - s0_basis
    st.metric("Current Basis (F - S)", round(basis_now, 2))

    # Simulate convergence
    days_range = np.arange(0, days_left + 1, 1)
    # Basis decays linearly toward zero
    basis_path = [basis_now * (1 - d/days_left) for d in days_range]
    futures_path = [s0_basis + b for b in basis_path]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=days_range, y=futures_path, mode='lines',
                             name='Futures Price', line=dict(color='blue', width=2)))
    fig.add_hline(y=s0_basis, line_dash="dash", line_color="red",
                  annotation_text=f"Spot = ₹{s0_basis}")
    fig.update_layout(title="Basis Convergence — Futures Price Approaches Spot",
                      xaxis_title=f"Days from Now (Expiry at day {int(days_left)})",
                      yaxis_title="Price (₹)")
    st.plotly_chart(fig, use_container_width=True)

    st.info(f"""
**Key Insight:** Today, basis = {round(basis_now,2)}.
At expiry, basis = 0 (convergence).
The basis will decay approximately {round(basis_now/days_left,2)} per day.
""")

# =========================================================
elif menu == "Marking to Market & Margins":
    st.header("💳 Marking to Market & Margin System")
    st.markdown("""
## The Margin System

The margin system is the **risk management backbone** of futures markets.
It protects the clearing house and eliminates counterparty risk.

## Types of Margins

| Margin Type | Description |
|---|---|
| **Initial Margin** | Deposit paid when opening a position (% of contract value) |
| **Maintenance Margin** | Minimum balance (usually 75% of initial margin) |
| **Variation Margin** | Daily settlement — gains credited, losses debited |
| **Margin Call** | When balance falls below maintenance margin |
| **Mark to Market (MTM)** | Daily revaluation of open positions |

## Daily MTM Calculation

$$\\text{Daily P&L} = (F_{today} - F_{yesterday}) \\times \\text{Lot Size} \\times \\text{No. of Contracts}$$
""")

    st.subheader("🔢 Margin Account Simulator")

    col1, col2, col3 = st.columns(3)
    with col1:
        entry_price = st.number_input("Entry Futures Price (₹)", value=22000.0)
        lot_size_m = st.number_input("Lot Size", value=25.0)
        n_lots = st.number_input("Number of Lots", value=2.0)
    with col2:
        initial_margin = st.number_input("Initial Margin (₹)", value=45000.0)
        maintenance_margin = st.number_input("Maintenance Margin (₹)", value=35000.0)
        pos = st.radio("Position", ["Long", "Short"])
    with col3:
        st.markdown("**Enter daily closing prices:**")

    n_days = int(st.number_input("Number of days to simulate", value=5, min_value=1, max_value=10, step=1))
    daily_prices = []
    cols = st.columns(n_days)
    defaults = [22100, 21900, 22200, 22050, 22350]
    for i in range(n_days):
        with cols[i % len(cols)]:
            p = st.number_input(f"Day {i+1} Price", value=float(defaults[i % len(defaults)]),
                                key=f"mtm_p_{i}")
            daily_prices.append(p)

    # Simulate margin account
    margin_balance = initial_margin
    mtm_data = []
    prev_price = entry_price

    for i, price in enumerate(daily_prices):
        if pos == "Long":
            daily_pnl = (price - prev_price) * lot_size_m * n_lots
        else:
            daily_pnl = (prev_price - price) * lot_size_m * n_lots

        margin_balance += daily_pnl
        margin_call = max(0, initial_margin - margin_balance) if margin_balance < maintenance_margin else 0

        if margin_call > 0:
            margin_balance += margin_call
            status = f"⚠️ MARGIN CALL: Pay ₹{margin_call:,.0f}"
        elif margin_balance > initial_margin * 1.5:
            status = "✅ Healthy"
        else:
            status = "✅ OK"

        mtm_data.append({
            "Day": i + 1,
            "Futures Price": price,
            "Daily P&L (₹)": round(daily_pnl, 2),
            "Margin Balance (₹)": round(margin_balance, 2),
            "Margin Call (₹)": round(margin_call, 2),
            "Status": status
        })
        prev_price = price

    df_mtm = pd.DataFrame(mtm_data)
    st.dataframe(df_mtm, use_container_width=True)

    cumulative_pnl = sum(r["Daily P&L (₹)"] for r in mtm_data)
    col1, col2 = st.columns(2)
    col1.metric("Cumulative P&L", currency(cumulative_pnl))
    col2.metric("Final Margin Balance", currency(mtm_data[-1]["Margin Balance (₹)"]))

    # Chart
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df_mtm["Day"], y=df_mtm["Margin Balance (₹)"],
                             mode='lines+markers', name='Margin Balance',
                             line=dict(color='blue', width=2)))
    fig.add_hline(y=maintenance_margin, line_dash="dash", line_color="red",
                  annotation_text=f"Maintenance Margin ₹{maintenance_margin:,.0f}")
    fig.add_hline(y=initial_margin, line_dash="dot", line_color="green",
                  annotation_text=f"Initial Margin ₹{initial_margin:,.0f}")
    fig.update_layout(title="Margin Account Balance Over Time",
                      xaxis_title="Day", yaxis_title="Balance (₹)")
    st.plotly_chart(fig, use_container_width=True)

# =========================================================
elif menu == "Payoff Diagrams":
    st.header("📈 Payoff Diagrams — Futures Positions")
    st.markdown("""
## Futures Payoff at Expiry

Unlike options, futures have **linear and symmetric payoffs** — no premium paid.

**Long Futures:** Profit when price rises, loss when price falls
**Short Futures:** Profit when price falls, loss when price rises
""")

    col1, col2 = st.columns(2)
    with col1:
        f0_pd = st.number_input("Futures Entry Price F₀ (₹)", value=22000.0)
        show_both = st.checkbox("Show both Long and Short", value=True)
    with col2:
        lot_pd = st.number_input("Lot Size", value=25.0, key="pd_lot")
        n_lot_pd = st.number_input("Number of Lots", value=1.0, key="pd_nlot")

    spot_range_pd = np.arange(f0_pd * 0.85, f0_pd * 1.15, f0_pd * 0.005)
    long_payoff = (spot_range_pd - f0_pd) * lot_pd * n_lot_pd
    short_payoff = (f0_pd - spot_range_pd) * lot_pd * n_lot_pd

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=spot_range_pd, y=long_payoff, mode='lines',
                             name='Long Futures (Buyer)', line=dict(color='green', width=2)))
    if show_both:
        fig.add_trace(go.Scatter(x=spot_range_pd, y=short_payoff, mode='lines',
                                 name='Short Futures (Seller)', line=dict(color='red', width=2)))
    fig.add_hline(y=0, line_color='black', line_width=1)
    fig.add_vline(x=f0_pd, line_dash='dash', line_color='navy',
                  annotation_text=f'F₀=₹{f0_pd}')
    fig.update_layout(
        title="Futures Payoff Diagram",
        xaxis_title="Spot Price at Expiry ST (₹)",
        yaxis_title="Profit / Loss (₹)",
        height=420
    )
    st.plotly_chart(fig, use_container_width=True)

    # BEP
    st.info(f"""
**Break-even point:** ST = F₀ = ₹{f0_pd}
- Long futures: Profit if ST > ₹{f0_pd} | Loss if ST < ₹{f0_pd}
- Short futures: Profit if ST < ₹{f0_pd} | Loss if ST > ₹{f0_pd}
- Maximum loss on long futures: unlimited (theoretically)
- Maximum loss on short futures: unlimited (theoretically)
""")

# =========================================================
elif menu == "Hedging with Futures":
    st.header("🛡️ Hedging with Futures")
    st.markdown("""
## What is a Hedge?

A **hedge** uses a futures position to **offset the risk** of an existing exposure.

## Basic Hedging Rules

| Situation | Hedge | Action |
|---|---|---|
| **Long the asset** (own it, fear price fall) | Short hedge | Sell futures |
| **Short the asset** (will buy later, fear price rise) | Long hedge | Buy futures |

## Perfect Hedge

$$\\text{Gain/Loss on hedge} = -\\text{Gain/Loss on spot position}$$

Net outcome: **locked-in price regardless of market movement**

## Hedge Effectiveness

$$HE = 1 - \\frac{\\text{Variance of hedged position}}{\\text{Variance of unhedged position}}$$

A perfect hedge has HE = 1 (100%)
""")

    st.subheader("🔢 Hedge Analysis Calculator")

    hedge_type = st.radio("Hedge Type", ["Short Hedge (Own asset, fear price fall)",
                                          "Long Hedge (Will buy asset, fear price rise)"])

    col1, col2 = st.columns(2)
    with col1:
        spot_now = st.number_input("Current Spot Price (₹)", value=1000.0)
        futures_now = st.number_input("Current Futures Price (₹)", value=1020.0)
        quantity = st.number_input("Quantity (units)", value=1000.0)
    with col2:
        spot_expiry = st.number_input("Spot Price at Expiry (₹)", value=950.0)
        futures_expiry = st.number_input("Futures Price at Expiry (₹)", value=952.0)
        lot_size_h = st.number_input("Lot Size", value=100.0)

    n_contracts = quantity / lot_size_h

    if "Short" in hedge_type:
        spot_pnl = (spot_expiry - spot_now) * quantity
        futures_pnl = (futures_now - futures_expiry) * quantity  # short futures
        hedge_verb = "Sold futures at"
    else:
        spot_pnl = (spot_now - spot_expiry) * quantity  # cost saved
        futures_pnl = (futures_expiry - futures_now) * quantity  # long futures gain
        hedge_verb = "Bought futures at"

    net_outcome = spot_pnl + futures_pnl
    effective_price = spot_now + net_outcome/quantity if "Short" in hedge_type else spot_expiry - futures_pnl/quantity

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Spot Market P&L", currency(spot_pnl))
    col2.metric("Futures Market P&L", currency(futures_pnl))
    col3.metric("Net P&L", currency(net_outcome))
    col4.metric("Effective Price Achieved", currency(effective_price))

    if "Short" in hedge_type:
        st.info(f"""
**Short Hedge Analysis:**
- Without hedge: Sold at ₹{spot_expiry} (loss of ₹{spot_now-spot_expiry}/unit)
- With hedge (short futures at ₹{futures_now}, closed at ₹{futures_expiry}):
  - Futures gain = ₹{round(futures_now-futures_expiry,2)}/unit
  - Effective selling price ≈ ₹{round(effective_price,2)} (close to original ₹{futures_now})
""")
    else:
        st.info(f"""
**Long Hedge Analysis:**
- Without hedge: Bought at ₹{spot_expiry}
- With hedge: Effective buying price ≈ ₹{round(effective_price,2)}
""")

    st.subheader("📊 Hedge vs No-Hedge Comparison")
    spot_scenarios = np.arange(spot_now * 0.8, spot_now * 1.2, spot_now * 0.02)
    if "Short" in hedge_type:
        unhedged_pnl = (spot_scenarios - spot_now) * quantity
        hedged_pnl = [(s - spot_now + futures_now - (s + (futures_expiry - spot_expiry))) * quantity
                      for s in spot_scenarios]
        hedged_pnl_simple = [(futures_now - futures_now) * quantity for _ in spot_scenarios]
    else:
        unhedged_pnl = (spot_now - spot_scenarios) * quantity
        hedged_pnl_simple = [0.0 for _ in spot_scenarios]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=spot_scenarios, y=unhedged_pnl, mode='lines',
                             name='Unhedged', line=dict(color='red', dash='dash')))
    fig.add_hline(y=0, line_color='black', line_width=1)
    fig.add_vline(x=spot_now, line_dash='dot', line_color='navy',
                  annotation_text=f'S₀=₹{spot_now}')
    fig.update_layout(title="Hedged vs Unhedged P&L",
                      xaxis_title="Spot Price at Expiry (₹)",
                      yaxis_title="P&L (₹)")
    st.plotly_chart(fig, use_container_width=True)

# =========================================================
elif menu == "Cross Hedge & Hedge Ratio":
    st.header("🔀 Cross Hedge & Optimal Hedge Ratio")
    st.markdown("""
## Cross Hedge

A **cross hedge** is used when the futures contract is on a **different but correlated asset**.

Example: Jet fuel (no futures) hedged using crude oil futures.

## Optimal Hedge Ratio (OHR)

$$h^* = \\rho \\times \\frac{\\sigma_S}{\\sigma_F}$$

Where:
- **ρ (rho)** = Correlation between spot and futures price changes
- **σ_S** = Standard deviation of spot price changes
- **σ_F** = Standard deviation of futures price changes

## Number of Contracts

$$N^* = h^* \\times \\frac{Q_A}{Q_F}$$

Where:
- **Q_A** = Size of position being hedged
- **Q_F** = Size of one futures contract
""")

    col1, col2, col3 = st.columns(3)
    with col1:
        rho = st.slider("Correlation ρ (spot vs futures)", -1.0, 1.0, 0.85, step=0.01)
        sigma_s = st.number_input("Std Dev of Spot Changes σ_S", value=0.015)
    with col2:
        sigma_f = st.number_input("Std Dev of Futures Changes σ_F", value=0.012)
        q_a = st.number_input("Position Size Q_A (units)", value=100000.0)
    with col3:
        q_f = st.number_input("Futures Contract Size Q_F (units)", value=1000.0)

    h_star = rho * sigma_s / sigma_f
    n_star = h_star * q_a / q_f
    hedge_effectiveness = rho**2

    col1, col2, col3 = st.columns(3)
    col1.metric("Optimal Hedge Ratio h*", round(h_star, 4))
    col2.metric("Optimal Contracts N*", round(n_star, 2))
    col3.metric("Hedge Effectiveness (ρ²)", pct(hedge_effectiveness * 100))

    st.latex(f"h^* = {rho} \\times \\frac{{{sigma_s}}}{{{sigma_f}}} = {round(h_star,4)}")
    st.latex(f"N^* = {round(h_star,4)} \\times \\frac{{{q_a}}}{{{q_f}}} = {round(n_star,2)} \\text{{ contracts}}")

    if hedge_effectiveness > 0.9:
        st.success(f"✅ Excellent hedge — {pct(hedge_effectiveness*100)} of variance eliminated")
    elif hedge_effectiveness > 0.7:
        st.info(f"Good hedge — {pct(hedge_effectiveness*100)} of variance eliminated")
    else:
        st.warning(f"⚠️ Imperfect hedge — high basis risk. Only {pct(hedge_effectiveness*100)} variance eliminated")

# =========================================================
elif menu == "Beta Hedging (Equity Portfolio)":
    st.header("📊 Beta Hedging — Stock Portfolio")
    st.markdown("""
## Hedging a Stock Portfolio with Index Futures

To hedge a stock portfolio using index futures:

$$N^* = \\beta_P \\times \\frac{P}{F_0 \\times L}$$

To **reduce beta** from β_P to β_T:

$$N^* = (\\beta_T - \\beta_P) \\times \\frac{P}{F_0 \\times L}$$

- **N* > 0:** Buy futures (increase beta)
- **N* < 0:** Sell futures (decrease beta, hedge)
- **β_T = 0:** Full hedge (zero systematic risk)
""")

    col1, col2 = st.columns(2)
    with col1:
        portfolio_value = st.number_input("Portfolio Value P (₹ Cr)", value=10.0)
        beta_p = st.number_input("Portfolio Beta β_P", value=1.3)
        beta_target = st.number_input("Target Beta β_T (0 = full hedge)", value=0.0)
    with col2:
        index_futures_price = st.number_input("Index Futures Price F₀", value=22000.0)
        lot_nifty = st.number_input("Lot Size (Nifty = 25)", value=25.0)

    portfolio_cr = portfolio_value * 1e7  # convert Cr to ₹
    f_contract_value = index_futures_price * lot_nifty

    n_full_hedge = beta_p * portfolio_cr / f_contract_value
    n_target = (beta_target - beta_p) * portfolio_cr / f_contract_value

    col1, col2, col3 = st.columns(3)
    col1.metric("Contracts for Full Hedge (β→0)", round(abs(n_full_hedge), 2))
    col2.metric("Contracts for Target Beta", round(abs(n_target), 2))
    col3.metric("Action", "SELL futures" if n_target < 0 else "BUY futures")

    st.success(f"""
**Contracts required = {round(abs(n_target),2)} {'(SELL)' if n_target < 0 else '(BUY)'} Nifty Futures**

Contract value = ₹{index_futures_price:,.0f} × {lot_nifty:.0f} = ₹{f_contract_value:,.0f}
Portfolio = ₹{portfolio_cr:,.0f} | β_P={beta_p} → β_T={beta_target}
""")

    st.subheader("Scenario: Market Falls 10%")
    market_fall = -10.0
    portfolio_change_unhedged = beta_p * market_fall
    portfolio_change_hedged = beta_target * market_fall

    col1, col2 = st.columns(2)
    col1.metric("Portfolio Change (Unhedged)", pct(portfolio_change_unhedged))
    col2.metric("Portfolio Change (After Hedge to β=0)", pct(portfolio_change_hedged))

    st.info(f"If market falls 10%, unhedged portfolio falls {abs(portfolio_change_unhedged)}%. After hedge: ~0% change.")

# =========================================================
elif menu == "Duration Hedging (Bond Portfolio)":
    st.header("📐 Duration Hedging — Bond Portfolio")
    st.markdown("""
## Hedging Interest Rate Risk with Bond Futures

To hedge a bond portfolio against interest rate movements:

$$N^* = -\\frac{P \\times D_P}{F_0 \\times D_F}$$

To **change duration** from D_P to D_T:

$$N^* = \\frac{(D_T - D_P) \\times P}{D_F \\times F_0}$$

Where:
- **P** = Value of bond portfolio
- **D_P** = Duration of portfolio (in years)
- **F₀** = Futures price
- **D_F** = Duration of futures (cheapest to deliver bond)
""")

    col1, col2 = st.columns(2)
    with col1:
        bond_portfolio = st.number_input("Bond Portfolio Value P (₹ Cr)", value=50.0)
        duration_p = st.number_input("Portfolio Duration D_P (years)", value=6.5)
        target_duration = st.number_input("Target Duration D_T (years)", value=0.0,
                                           help="0 = fully hedged")
    with col2:
        futures_price_bond = st.number_input("Bond Futures Price F₀ (₹)", value=98.5)
        duration_f = st.number_input("Duration of Futures Contract D_F (years)", value=7.2)
        face_value_futures = st.number_input("Face Value of Futures Contract (₹ Cr)", value=1.0)

    p_val = bond_portfolio * 1e7
    f_val = futures_price_bond/100 * face_value_futures * 1e7

    n_hedge = (target_duration - duration_p) * p_val / (duration_f * f_val)

    col1, col2, col3 = st.columns(3)
    col1.metric("Contracts Required", round(abs(n_hedge), 2))
    col2.metric("Action", "SELL futures" if n_hedge < 0 else "BUY futures")
    col3.metric("Hedge Type", "Short Hedge (reducing duration)" if n_hedge < 0 else "Long Hedge (increasing duration)")

    st.success(f"""
N* = ({target_duration} - {duration_p}) × ₹{bond_portfolio}Cr / ({duration_f} × ₹{round(f_val/1e7,2)}Cr)
= **{round(n_hedge,2)} contracts** ({'SELL' if n_hedge<0 else 'BUY'})
""")

    st.subheader("Interest Rate Sensitivity")
    dy = st.slider("Interest Rate Change Δy (%)", -2.0, 2.0, 1.0, step=0.1)
    unhedged_change = -duration_p * dy/100 * bond_portfolio
    hedged_change = -target_duration * dy/100 * bond_portfolio

    col1, col2 = st.columns(2)
    col1.metric(f"Portfolio Change (Unhedged) for {dy}% rate move",
                f"₹{round(unhedged_change,4)} Cr")
    col2.metric(f"Portfolio Change (After Hedge)",
                f"₹{round(hedged_change,4)} Cr")

# =========================================================
elif menu == "Speculation with Futures":
    st.header("📈 Speculation with Futures")
    st.markdown("""
## How Speculators Use Futures

Speculators take **directional bets** on price movements using futures,
benefiting from **leverage** (small margin controls large notional).

**Leverage Effect:**
$$\\text{Return on Margin} = \\frac{\\text{Futures P\\&L}}{\\text{Initial Margin}} \\times 100$$
""")

    col1, col2 = st.columns(2)
    with col1:
        view = st.radio("Market View", ["Bullish (Buy futures)", "Bearish (Sell futures)"])
        entry_f = st.number_input("Entry Futures Price (₹)", value=22000.0)
        target_f = st.number_input("Price Target (₹)", value=22500.0 if "Bullish" in view else 21500.0)
        stop_loss_f = st.number_input("Stop Loss (₹)", value=21700.0 if "Bullish" in view else 22300.0)
    with col2:
        lot_spec = st.number_input("Lot Size", value=25.0, key="spec_lot")
        n_lots_spec = st.number_input("Number of Lots", value=3.0)
        margin_pct_spec = st.number_input("Margin Rate (%)", value=9.0)

    contract_val = entry_f * lot_spec * n_lots_spec
    margin_amt = contract_val * margin_pct_spec / 100

    if "Bullish" in view:
        profit_at_target = (target_f - entry_f) * lot_spec * n_lots_spec
        loss_at_sl = (stop_loss_f - entry_f) * lot_spec * n_lots_spec
    else:
        profit_at_target = (entry_f - target_f) * lot_spec * n_lots_spec
        loss_at_sl = (entry_f - stop_loss_f) * lot_spec * n_lots_spec

    leverage = contract_val / margin_amt
    rr_ratio = abs(profit_at_target / loss_at_sl) if loss_at_sl != 0 else 0

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Margin Deployed", currency(margin_amt))
    col2.metric("Profit at Target", currency(profit_at_target))
    col3.metric("Loss at Stop Loss", currency(loss_at_sl))
    col4.metric("Risk:Reward Ratio", f"1:{round(rr_ratio,2)}")

    col1, col2 = st.columns(2)
    col1.metric("Leverage", f"{round(leverage,1)}x")
    col2.metric("Return on Margin at Target", pct(profit_at_target/margin_amt*100))

    if rr_ratio >= 2:
        st.success(f"✅ Good trade setup — R:R ratio = 1:{round(rr_ratio,2)} (target ≥ 2:1)")
    else:
        st.warning(f"⚠️ Unfavourable R:R ratio = 1:{round(rr_ratio,2)} — reconsider target/stop loss")

# =========================================================
elif menu == "Arbitrage with Futures":
    st.header("⚡ Arbitrage with Futures")
    st.markdown("""
## Cash & Carry Arbitrage

When **futures price > fair price** (overpriced):
1. Buy underlying in spot market (financed by borrowing)
2. Sell (short) futures
3. At expiry: Deliver underlying, repay loan, keep risk-free profit

## Reverse Cash & Carry

When **futures price < fair price** (underpriced):
1. Short sell underlying in spot market
2. Buy (long) futures
3. Invest proceeds at risk-free rate
4. At expiry: Take delivery using futures, return borrowed shares

## No-Arbitrage Condition

$$S_0 \\times e^{(r-d)T} - \\epsilon \\leq F_0 \\leq S_0 \\times e^{(r-d)T} + \\epsilon$$

Where **ε** = transaction costs
""")

    col1, col2, col3 = st.columns(3)
    with col1:
        s0_arb = st.number_input("Spot Price S₀", value=22000.0)
        f0_arb = st.number_input("Actual Futures Price F₀", value=22300.0)
    with col2:
        r_arb = st.number_input("Borrowing Rate r (%)", value=7.0)
        d_arb = st.number_input("Dividend Yield d (%)", value=1.5)
        T_arb = st.number_input("Days to Expiry", value=30.0)
    with col3:
        transaction_cost = st.number_input("Transaction Cost (%)", value=0.1)
        lot_arb = st.number_input("Lot Size", value=25.0)
        n_lots_arb = st.number_input("Lots", value=10.0)

    T_yr_arb = T_arb/365
    fair_f = s0_arb * np.exp((r_arb/100 - d_arb/100) * T_yr_arb)
    tc = s0_arb * transaction_cost/100
    upper_band = fair_f + tc
    lower_band = fair_f - tc
    mispricing_arb = f0_arb - fair_f

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Fair Futures Price", round(fair_f, 2))
    col2.metric("Actual Futures Price", f0_arb)
    col3.metric("Mispricing", round(mispricing_arb, 2))
    col4.metric("Transaction Cost Band", f"±{round(tc,2)}")

    if f0_arb > upper_band:
        arb_profit = (f0_arb - fair_f - tc) * lot_arb * n_lots_arb
        st.error(f"""
🚨 **Cash & Carry Arbitrage Opportunity!**
Futures overpriced by ₹{round(f0_arb-upper_band,2)}

**Steps:**
1. Borrow ₹{round(s0_arb*lot_arb*n_lots_arb,0):,.0f} at {r_arb}%
2. Buy {n_lots_arb*lot_arb:.0f} units of underlying at ₹{s0_arb}
3. Sell {n_lots_arb:.0f} futures contracts at ₹{f0_arb}
4. At expiry: Deliver, repay loan → **Profit ≈ ₹{round(arb_profit,2)}**
""")
    elif f0_arb < lower_band:
        arb_profit = (fair_f - f0_arb - tc) * lot_arb * n_lots_arb
        st.success(f"""
✅ **Reverse Cash & Carry Arbitrage Opportunity!**
Futures underpriced by ₹{round(lower_band-f0_arb,2)}

**Steps:**
1. Short sell {n_lots_arb*lot_arb:.0f} units at ₹{s0_arb}
2. Invest proceeds at {r_arb}%
3. Buy {n_lots_arb:.0f} futures at ₹{f0_arb}
4. At expiry: Take delivery → **Profit ≈ ₹{round(arb_profit,2)}**
""")
    else:
        st.success(f"✅ No arbitrage opportunity — futures within no-arbitrage band [₹{round(lower_band,2)}, ₹{round(upper_band,2)}]")

# =========================================================
elif menu == "Stock Index Futures":
    st.header("📊 Stock Index Futures")
    st.markdown("""
## Index Futures in India (NSE)

| Contract | Underlying | Lot Size | Expiry |
|---|---|---|---|
| Nifty 50 Futures | NSE Nifty 50 | 25 | Last Thursday |
| Bank Nifty Futures | Bank Nifty | 15 | Last Thursday |
| Fin Nifty Futures | Nifty Financial Services | 40 | Last Tuesday |
| Midcap Nifty Futures | Nifty Midcap Select | 50 | Last Monday |
| Sensex Futures | BSE Sensex | 10 | Last Friday |

## Nifty Futures Pricing

$$F_0 = Nifty_{spot} \\times e^{(r-d)T}$$

## Applications

1. **Portfolio hedging** — hedge equity portfolio with short Nifty futures
2. **Index speculation** — bet on market direction
3. **Arbitrage** — exploit index-futures mispricing
4. **Asset allocation** — adjust market exposure quickly
""")

    col1, col2 = st.columns(2)
    with col1:
        nifty_spot = st.number_input("Nifty Spot", value=22000.0)
        rf_nifty = st.number_input("Risk-free Rate (%)", value=7.0)
        div_yield_nifty = st.number_input("Nifty Dividend Yield (%)", value=1.5)
    with col2:
        days_nifty = st.number_input("Days to Expiry", value=30.0)
        actual_nifty_fut = st.number_input("Actual Nifty Futures", value=22150.0)
        lot_nifty_calc = st.number_input("Lot Size", value=25.0)

    T_nifty = days_nifty/365
    fair_nifty = nifty_spot * np.exp((rf_nifty/100 - div_yield_nifty/100) * T_nifty)
    basis_nifty = actual_nifty_fut - nifty_spot

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Nifty Spot", nifty_spot)
    col2.metric("Fair Futures", round(fair_nifty, 2))
    col3.metric("Actual Futures", actual_nifty_fut)
    col4.metric("Basis (Fut-Spot)", round(basis_nifty, 2))

    contract_value_nifty = actual_nifty_fut * lot_nifty_calc
    st.metric("Value of 1 Nifty Futures Contract", currency(contract_value_nifty))

    st.subheader("📅 NSE Expiry Calendar Logic")
    st.info("""
**NSE Index Futures have 3 monthly contracts:**
- Near month (current month)
- Next month
- Far month (month after next)

Expiry = Last Thursday of each month (or Wednesday if Thursday is holiday)

**Rollover:** Just before near-month expiry, traders roll to next month
(close near-month position, open next-month position)

**India VIX:** Volatility index — when VIX rises, hedge with more contracts
""")

# =========================================================
elif menu == "Currency Forwards & Futures":
    st.header("💱 Currency Forwards & Futures")
    st.markdown("""
## Interest Rate Parity (IRP) — Pricing Currency Forwards

$$F_0 = S_0 \\times \\frac{(1 + r_{domestic})^T}{(1 + r_{foreign})^T}$$

Or with continuous compounding:

$$F_0 = S_0 \\times e^{(r_d - r_f)T}$$

Where:
- **S₀** = Current spot rate (domestic/foreign, e.g., INR/USD)
- **r_d** = Domestic (Indian) interest rate
- **r_f** = Foreign (US) interest rate
""")

    col1, col2 = st.columns(2)
    with col1:
        spot_fx = st.number_input("USD/INR Spot Rate S₀", value=83.50)
        r_india = st.number_input("India Interest Rate r_d (%)", value=7.0)
        r_us = st.number_input("US Interest Rate r_f (%)", value=5.3)
    with col2:
        T_fx = st.number_input("Forward Period (months)", value=3.0)
        actual_forward = st.number_input("Bank's Actual Forward Rate", value=83.90)

    T_fx_yr = T_fx / 12
    fair_forward_fx = spot_fx * np.exp((r_india/100 - r_us/100) * T_fx_yr)
    forward_premium = (fair_forward_fx - spot_fx) / spot_fx * 100 * (12/T_fx)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Fair Forward Rate", round(fair_forward_fx, 4))
    col2.metric("Actual Bank Rate", actual_forward)
    col3.metric("Forward Premium (Annual)", pct(forward_premium))
    col4.metric("INR at", "Discount" if forward_premium > 0 else "Premium")

    st.subheader("🏢 Hedging Example — Indian Exporter")
    export_usd = st.number_input("Export receivable (USD)", value=1000000.0)
    hedge_fwd = st.radio("Hedge using:", ["Forward Contract", "USD/INR Futures (NSE)"])

    inr_at_forward = export_usd * fair_forward_fx
    inr_at_spot = export_usd * spot_fx

    col1, col2 = st.columns(2)
    col1.metric("INR received at Spot (today)", currency(inr_at_spot))
    col2.metric("INR locked via Forward", currency(inr_at_forward))

    st.info(f"""
**By entering a forward/selling USD futures:**
- Locked-in INR = ₹{currency(inr_at_forward)}
- Forward premium earned = ₹{currency(inr_at_forward - inr_at_spot)}
- Exporter is protected from INR appreciation
""")

    st.subheader("NSE Currency Futures Contract")
    st.table(pd.DataFrame({
        "Feature": ["Contract", "Lot Size", "Tick Size", "Expiry", "Settlement"],
        "USD/INR": ["USD/INR", "1000 USD", "0.25 paisa", "Last working day of month", "Cash (RBI reference rate)"],
        "EUR/INR": ["EUR/INR", "1000 EUR", "0.25 paisa", "Last working day", "Cash"],
        "GBP/INR": ["GBP/INR", "1000 GBP", "0.25 paisa", "Last working day", "Cash"],
    }))

# =========================================================
elif menu == "Commodity Futures":
    st.header("🛢️ Commodity Futures")
    st.markdown("""
## Commodity Futures in India

Primary exchange: **MCX (Multi Commodity Exchange)** and NCDEX

| Commodity | Exchange | Lot Size | Unit |
|---|---|---|---|
| Gold | MCX | 100 grams | ₹/10g |
| Silver | MCX | 30 kg | ₹/kg |
| Crude Oil | MCX | 100 barrels | ₹/barrel |
| Natural Gas | MCX | 1250 mmBtu | ₹/mmBtu |
| Cotton | NCDEX | 4 bales | ₹/quintal |
| Soybean | NCDEX | 10 MT | ₹/quintal |

## Commodity Futures Pricing (with Storage Cost)

$$F_0 = (S_0 + U) \\times e^{rT} - Y$$

Where:
- **U** = PV of storage costs
- **Y** = Convenience yield (benefit of holding physical commodity)

**Convenience Yield** = Non-monetary benefit of having physical inventory
(e.g., can run factory even if market disrupted)
""")

    col1, col2 = st.columns(2)
    with col1:
        commodity = st.selectbox("Select Commodity", ["Gold", "Crude Oil", "Silver", "Natural Gas"])
        spot_comm = st.number_input("Spot Price (₹)", value=72000.0 if commodity=="Gold" else 6500.0)
        r_comm = st.number_input("Risk-free Rate r (%)", value=7.0)
    with col2:
        T_comm = st.number_input("Time to Expiry (months)", value=3.0)
        storage_pct = st.number_input("Storage Cost (% per annum)", value=1.5)
        convenience_yield = st.number_input("Convenience Yield (% per annum)", value=0.5)

    T_yr_comm = T_comm / 12
    storage_cost = spot_comm * storage_pct/100 * T_yr_comm
    F0_comm = (spot_comm + storage_cost) * np.exp((r_comm/100 - convenience_yield/100) * T_yr_comm)
    F0_simple_comm = spot_comm * (1 + (r_comm/100 + storage_pct/100 - convenience_yield/100) * T_yr_comm)

    col1, col2, col3 = st.columns(3)
    col1.metric("Spot Price", currency(spot_comm))
    col2.metric("Fair Futures Price", currency(round(F0_comm, 2)))
    col3.metric("Cost of Carry", currency(round(F0_comm - spot_comm, 2)))

    st.subheader("Backwardation in Commodity Markets")
    st.info("""
**Normal Backwardation** (common in commodities):
Futures price < Spot price due to high convenience yield

Example: When oil inventories are low, holding physical crude is very valuable.
Convenience yield can exceed storage cost + interest → Futures trade BELOW spot

**Contango** (common in financial futures):
Futures > Spot (normal when cost of carry > convenience yield)
""")

# =========================================================
elif menu == "Interest Rate Futures":
    st.header("📈 Interest Rate Futures")
    st.markdown("""
## Types of Interest Rate Futures

| Contract | Underlying | Use |
|---|---|---|
| **T-Bill Futures** | 91-day Treasury Bills | Short-term rate hedging |
| **Bond Futures** | Government Bonds | Long-term rate hedging |
| **Eurodollar Futures (CME)** | 3-month LIBOR/SOFR | Global rate hedging |

## T-Bill Futures Pricing (India)

$$F_0 = 100 - r_{forward}$$

(Price quoted as 100 minus annualised yield)

## Bond Futures Pricing

$$F_0 = (S_0 - I) \\times e^{rT}$$

**Cheapest to Deliver (CTD):**
The bond that is most economical for the short to deliver.

$$\\text{Cost of delivery} = \\text{Quoted Price} - (F_0 \\times \\text{Conversion Factor})$$
""")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**T-Bill Futures**")
        r_tbill = st.number_input("Expected 91-day T-Bill Yield at Expiry (%)", value=6.80)
        tbill_futures_price = 100 - r_tbill
        st.metric("T-Bill Futures Price", round(tbill_futures_price, 4))

        r_tbill_today = st.number_input("Current 91-day T-Bill Yield (%)", value=7.0)
        if r_tbill_today > r_tbill:
            st.success("View: Rates will FALL → Buy T-Bill Futures (price rises)")
        else:
            st.warning("View: Rates will RISE → Sell T-Bill Futures (price falls)")

    with col2:
        st.markdown("**Bond Duration Hedge**")
        bond_port_ir = st.number_input("Bond Portfolio Value (₹ Cr)", value=100.0)
        dur_port_ir = st.number_input("Portfolio Duration (yrs)", value=7.5)
        fut_price_ir = st.number_input("Bond Futures Price (₹)", value=98.0)
        dur_ctd = st.number_input("CTD Duration (yrs)", value=8.2)
        face_fut = st.number_input("Face Value of Futures (₹ Cr)", value=1.0)

        n_ir = -(dur_port_ir * bond_port_ir) / (dur_ctd * fut_price_ir/100 * face_fut)
        st.metric("Contracts to SELL (short hedge)", round(abs(n_ir), 0))

    st.info("""
**Key Insight:** When interest rates rise, bond prices FALL.
To protect a bond portfolio from rising rates: **SELL bond futures** (short hedge).
If rates rise: futures price falls, short futures profit offsets bond portfolio loss.
""")

# =========================================================
elif menu == "Backwardation vs Contango":
    st.header("📉 Backwardation vs Contango")
    st.markdown("""
## Market Structures

| Structure | Definition | Common In |
|---|---|---|
| **Normal Contango** | F₀ > S₀ (futures above spot) | Gold, financial futures |
| **Normal Backwardation** | F₀ < S₀ (futures below spot) | Commodities with high convenience yield |

## Why Does This Matter?

**Contango (F₀ > S₀):**
- Occurs when cost of carry (r + storage) > convenience yield
- Long futures positions lose as futures converge DOWN to spot
- Short futures positions profit from convergence

**Backwardation (F₀ < S₀):**
- Occurs when convenience yield > cost of carry
- Long futures positions profit as futures converge UP to spot
- Short futures positions lose from convergence
""")

    col1, col2 = st.columns(2)
    with col1:
        s0_cbs = st.number_input("Current Spot Price (₹)", value=22000.0)
        near_fut = st.number_input("Near-month Futures (₹)", value=22150.0)
        mid_fut = st.number_input("Mid-month Futures (₹)", value=22300.0)
        far_fut = st.number_input("Far-month Futures (₹)", value=22450.0)
    with col2:
        pass

    terms = ["Spot", "Near (1M)", "Mid (2M)", "Far (3M)"]
    prices = [s0_cbs, near_fut, mid_fut, far_fut]

    fig = go.Figure()
    color = 'blue' if near_fut > s0_cbs else 'red'
    fig.add_trace(go.Scatter(x=terms, y=prices, mode='lines+markers',
                             marker=dict(size=10), line=dict(color=color, width=2)))
    fig.update_layout(title="Futures Curve — Contango or Backwardation?",
                      xaxis_title="Contract Month", yaxis_title="Price (₹)")
    st.plotly_chart(fig, use_container_width=True)

    if near_fut > s0_cbs and mid_fut > near_fut:
        st.info("📈 **CONTANGO** — Upward sloping curve. Normal for financial futures.")
    elif near_fut < s0_cbs and mid_fut < near_fut:
        st.warning("📉 **BACKWARDATION** — Downward sloping curve. Common in commodities.")
    else:
        st.info("Humped or irregular curve — mixed market signals.")

# =========================================================
elif menu == "Forwards vs Futures":
    st.header("⚖️ Forwards vs Futures — Comprehensive Comparison")

    comparison = pd.DataFrame({
        "Feature": [
            "Traded on", "Standardisation", "Counterparty Risk",
            "Marking to Market", "Margin Required", "Liquidity",
            "Delivery", "Default Risk", "Customisation",
            "Price transparency", "Termination",
            "Typical Users", "Regulation", "Settlement",
        ],
        "Forward Contract": [
            "OTC (banks, dealers)", "None — fully flexible",
            "High — no clearing house", "No — only at expiry",
            "None (usually)", "Low — illiquid",
            "Usually physical delivery", "Yes — either party can default",
            "Fully customisable", "Private — not public",
            "Difficult — need counterparty consent",
            "Corporations, banks, exporters/importers",
            "None (OTC — bilateral)",
            "Single payment at maturity"
        ],
        "Futures Contract": [
            "Exchange (NSE, MCX, CME)", "Standardised (lot size, expiry)",
            "Very low — clearing house", "Yes — daily MTM",
            "Yes (Initial + Variation Margin)", "High — exchange traded",
            "Usually cash settled (India)", "Very low — clearing house guarantees",
            "Fixed terms only", "Public — real-time prices",
            "Easy — close position in market",
            "Speculators, hedgers, arbitrageurs",
            "SEBI, exchange rules",
            "Daily MTM + final settlement"
        ]
    })
    st.table(comparison)

    st.subheader("📊 When to Use Which?")
    col1, col2 = st.columns(2)
    with col1:
        st.success("""
**Use FORWARD when:**
- Exact amount and date needed (customisation)
- No daily margin capacity
- Physical delivery required
- Large notional (currency hedging by exporters)
- Long-term hedge (>1 year)
- OTC pricing more competitive
        """)
    with col2:
        st.info("""
**Use FUTURES when:**
- Standard lot sizes acceptable
- Easy entry/exit required (liquid market)
- Short-term hedge (< 1 year)
- Speculation with leverage
- Arbitrage (price transparency)
- Regulatory requirement for exchange trading
        """)

# =========================================================
elif menu == "Indian Derivatives Market":
    st.header("🇮🇳 Indian Derivatives Market")
    st.markdown("""
## Evolution of India's Derivatives Market

| Year | Milestone |
|---|---|
| 1875 | Cotton trading in Bombay Cotton Exchange (early commodity derivatives) |
| 1952 | FCRA — Forward Contracts (Regulation) Act |
| 2000 | BSE launches Sensex futures (June), NSE launches Nifty futures (June) |
| 2001 | Stock options and stock futures launched |
| 2003 | NSE surpasses world records in derivatives volume |
| 2008 | Currency futures launched (USD/INR) |
| 2010 | Interest rate futures |
| 2014 | Commodity derivatives moved to SEBI regulation |
| 2022–24 | India = World's largest derivatives exchange (by contracts) |

## Key Regulators & Exchanges

| Entity | Role |
|---|---|
| **SEBI** | Regulates equity, currency derivatives |
| **RBI** | Regulates OTC forex derivatives, currency forwards |
| **NSE** | Equity, index, currency derivatives |
| **BSE** | Equity, index derivatives |
| **MCX** | Commodity futures (gold, silver, crude, metals) |
| **NCDEX** | Agricultural commodity futures |
| **NSCCL** | Clearing house for NSE (guarantees settlement) |

## Current Market Size (Approximate 2024)

| Metric | Value |
|---|---|
| NSE Daily Turnover (F&O) | ~₹500-600 lakh crore notional |
| Open Interest (Nifty Futures) | ~₹2-3 lakh crore |
| Most active contract | Nifty 50 Weekly Options |
| Nifty Futures Lot | 25 units |
| Bank Nifty Futures Lot | 15 units |
""")

    st.subheader("📋 SEBI Margin Rules (Post-2021 Reform)")
    st.info("""
**SEBI's Peak Margin Rules (Aug 2021):**
- Upfront margin required BEFORE taking position
- Minimum margin = SPAN + Exposure margin
- SPAN margin: Statistical measure (99% VaR, 3-day horizon)
- Exposure margin: Additional buffer
- MTM loss charged same day (T+0)
- Client-level position limits enforced strictly
""")

    st.subheader("📈 Nifty Futures — Live Metrics Dashboard")
    nifty = 22000
    col1, col2, col3, col4, col5 = st.columns(5)
    col1.metric("Nifty Spot (sample)", "22,000")
    col2.metric("Near Month Futures", "22,150")
    col3.metric("Basis", "+150")
    col4.metric("Lot Size", "25")
    col5.metric("Contract Value", "₹5,53,750")

    st.warning("⚠️ Note: Use NSE website (nseindia.com) for live market data.")

# =========================================================
elif menu == "Step-by-Step Solver":
    st.header("🧠 Step-by-Step Solver")

    problem = st.selectbox("Choose Problem", [
        "Forward Price (Cost of Carry)",
        "Futures Payoff — Long",
        "Futures Payoff — Short",
        "Optimal Hedge Ratio",
        "Beta Hedging (N* contracts)",
        "Cash & Carry Arbitrage Profit",
        "Currency Forward (IRP)",
        "Daily MTM P&L",
    ])

    if problem == "Forward Price (Cost of Carry)":
        s0 = st.number_input("Spot Price S₀ (₹)", value=1000.0)
        r = st.number_input("Risk-free Rate r (%)", value=8.0)
        T = st.number_input("Time (years)", value=0.5)
        d = st.number_input("Dividend Yield d (%)", value=2.0)
        F0 = s0 * np.exp((r/100 - d/100) * T)
        st.write("**Step 1:** Formula: F₀ = S₀ × e^((r-d)T)")
        st.latex(f"F_0 = {s0} \\times e^{{({r/100}-{d/100})\\times{T}}}")
        st.success(f"F₀ = ₹{round(F0,4)}")

    elif problem == "Futures Payoff — Long":
        f0 = st.number_input("Entry Futures Price F₀ (₹)", value=1050.0)
        sT = st.number_input("Spot Price at Expiry ST (₹)", value=1100.0)
        lot = st.number_input("Lot Size", value=100.0)
        lots = st.number_input("Lots", value=5.0)
        payoff = (sT - f0) * lot * lots
        st.write("**Step 1:** Payoff (Long) = (ST - F₀) × Lot × Contracts")
        st.latex(f"= ({sT} - {f0}) \\times {lot} \\times {lots} = {round(payoff,2)}")
        st.success(f"Payoff = ₹{round(payoff,2)} ({'Profit' if payoff>0 else 'Loss'})")

    elif problem == "Futures Payoff — Short":
        f0 = st.number_input("Entry Futures Price F₀ (₹)", value=1050.0, key="sp_f0")
        sT = st.number_input("Spot Price at Expiry ST (₹)", value=980.0, key="sp_st")
        lot = st.number_input("Lot Size", value=100.0, key="sp_lot")
        lots = st.number_input("Lots", value=5.0, key="sp_lots")
        payoff = (f0 - sT) * lot * lots
        st.write("**Step 1:** Payoff (Short) = (F₀ - ST) × Lot × Contracts")
        st.latex(f"= ({f0} - {sT}) \\times {lot} \\times {lots} = {round(payoff,2)}")
        st.success(f"Payoff = ₹{round(payoff,2)} ({'Profit' if payoff>0 else 'Loss'})")

    elif problem == "Optimal Hedge Ratio":
        rho = st.number_input("Correlation ρ", value=0.85)
        sig_s = st.number_input("σ_S (spot std dev)", value=0.015)
        sig_f = st.number_input("σ_F (futures std dev)", value=0.012)
        q_a = st.number_input("Position Q_A", value=100000.0)
        q_f = st.number_input("Contract Size Q_F", value=1000.0)
        h_star = rho * sig_s / sig_f
        n_star = h_star * q_a / q_f
        st.write("**Step 1:** h* = ρ × σ_S / σ_F")
        st.latex(f"h^* = {rho} \\times {sig_s}/{sig_f} = {round(h_star,4)}")
        st.write("**Step 2:** N* = h* × Q_A / Q_F")
        st.success(f"N* = {round(h_star,4)} × {q_a}/{q_f} = {round(n_star,2)} contracts")

    elif problem == "Beta Hedging (N* contracts)":
        beta_p = st.number_input("Portfolio Beta β_P", value=1.3)
        portfolio = st.number_input("Portfolio Value (₹)", value=10000000.0)
        f0_idx = st.number_input("Index Futures Price", value=22000.0)
        lot = st.number_input("Lot Size", value=25.0, key="bh_lot")
        beta_t = st.number_input("Target Beta β_T", value=0.0)
        n = (beta_t - beta_p) * portfolio / (f0_idx * lot)
        st.write("**Formula:** N* = (β_T - β_P) × P / (F₀ × L)")
        st.latex(f"N^* = ({beta_t}-{beta_p}) \\times {portfolio} / ({f0_idx} \\times {lot}) = {round(n,2)}")
        st.success(f"N* = {round(abs(n),2)} contracts to {'SELL' if n<0 else 'BUY'}")

    elif problem == "Cash & Carry Arbitrage Profit":
        s0 = st.number_input("Spot Price", value=22000.0, key="arb_s0")
        f0 = st.number_input("Actual Futures Price", value=22300.0, key="arb_f0")
        r = st.number_input("Risk-free Rate (%)", value=7.0, key="arb_r")
        T = st.number_input("Time (years)", value=0.25, key="arb_T")
        tc = st.number_input("Transaction Cost (₹)", value=20.0)
        fair = s0 * np.exp(r/100 * T)
        profit = f0 - fair - tc
        st.write("**Step 1:** Fair F₀ = S₀ × e^(rT)")
        st.latex(f"Fair = {s0} \\times e^{{{r/100}\\times{T}}} = {round(fair,2)}")
        st.write("**Step 2:** Profit = Actual F₀ - Fair F₀ - TC")
        st.success(f"Profit = {f0} - {round(fair,2)} - {tc} = ₹{round(profit,2)} per unit")

    elif problem == "Currency Forward (IRP)":
        spot = st.number_input("USD/INR Spot", value=83.50)
        r_d = st.number_input("India Rate r_d (%)", value=7.0)
        r_f = st.number_input("US Rate r_f (%)", value=5.3)
        T = st.number_input("Time (years)", value=0.25)
        F0 = spot * np.exp((r_d/100 - r_f/100) * T)
        st.write("**Formula:** F₀ = S₀ × e^((r_d - r_f)T)")
        st.latex(f"F_0 = {spot} \\times e^{{({r_d/100}-{r_f/100})\\times{T}}}")
        st.success(f"F₀ = ₹{round(F0,4)} per USD")

    elif problem == "Daily MTM P&L":
        f_prev = st.number_input("Previous Day Futures Price", value=22000.0)
        f_today = st.number_input("Today's Futures Price", value=22200.0)
        lot = st.number_input("Lot Size", value=25.0, key="mtm_lot")
        n_c = st.number_input("Number of Contracts", value=2.0, key="mtm_nc")
        pos = st.radio("Position", ["Long", "Short"], key="mtm_pos")
        if pos == "Long":
            pnl = (f_today - f_prev) * lot * n_c
        else:
            pnl = (f_prev - f_today) * lot * n_c
        st.write("**Daily MTM P&L = (Today - Prev) × Lot × Contracts**" if pos=="Long"
                 else "**Daily MTM P&L = (Prev - Today) × Lot × Contracts**")
        st.success(f"MTM P&L = ₹{round(pnl,2)} ({'Credit' if pnl>0 else 'Debit'})")

# =========================================================
elif menu == "AI Hint System":
    st.header("🤖 AI Hint System")
    problems_h = {
        "Forward Price": {
            "q": "S₀=₹1000, r=8%, T=6 months (0.5yr). No income. Find fair forward price.",
            "correct": 1000 * np.exp(0.08 * 0.5),
            "hints": ["F₀ = S₀ × e^(rT)",
                      "= 1000 × e^(0.08 × 0.5)",
                      "= 1000 × e^(0.04) = 1000 × 1.04081"],
            "formula": r"F_0 = 1000 \times e^{0.04} = 1040.81"
        },
        "Long Futures Payoff": {
            "q": "Entered long futures at ₹1050. Spot at expiry = ₹1120. Lot size = 200. 3 lots.",
            "correct": (1120 - 1050) * 200 * 3,
            "hints": ["Payoff (Long) = (ST - F₀) × Lot × Contracts",
                      "= (1120 - 1050) × 200 × 3",
                      "= 70 × 200 × 3"],
            "formula": r"Payoff = (1120-1050) \times 200 \times 3 = 42000"
        },
        "Beta Hedge": {
            "q": "Portfolio = ₹1Cr, β=1.4. Nifty futures at ₹22,000. Lot=25. Full hedge (β→0).",
            "correct": abs((0 - 1.4) * 10000000 / (22000 * 25)),
            "hints": ["N* = (β_T - β_P) × P / (F₀ × L)",
                      "= (0 - 1.4) × 1,00,00,000 / (22000 × 25)",
                      "= -14000000 / 550000"],
            "formula": r"N^* = \frac{(0-1.4) \times 1{,}00{,}00{,}000}{22000 \times 25} = -25.45 \approx 25 \text{ contracts SELL}"
        }
    }
    sel = st.selectbox("Choose Problem", list(problems_h.keys()))
    prob = problems_h[sel]
    st.markdown(f"**Problem:** {prob['q']}")
    ans = st.number_input("Your Answer", value=0.0, key="der_hint_ans")
    if st.button("Check Answer"):
        correct = prob["correct"]
        if abs(ans - correct) < abs(correct) * 0.02:
            st.success(f"✅ Correct! = {round(correct, 4)}")
            st.balloons()
        else:
            st.error("❌ Use hints below.")
    for i, h in enumerate(prob["hints"], 1):
        if st.checkbox(f"Hint {i}", key=f"derh_{sel}_{i}"):
            st.info(f"💡 {h}")
    if st.checkbox("Show Solution", key=f"ders_{sel}"):
        st.latex(prob["formula"])

# =========================================================
elif menu == "Quiz Engine":
    st.header("📝 Derivatives Quiz Engine")
    difficulty = st.selectbox("Difficulty", ["Beginner", "Intermediate", "Advanced"])
    if "der_quiz_gen" not in st.session_state or st.button("🔄 New Question"):
        if difficulty == "Beginner":
            st.session_state.der_s0 = random.choice([1000,1200,1500,2000])
            st.session_state.der_r = random.choice([6,7,8,9])
            st.session_state.der_T = random.choice([0.25,0.5,0.75,1.0])
            st.session_state.der_type = "forward"
        elif difficulty == "Intermediate":
            st.session_state.der_f0 = random.choice([1000,1100,1200,1500])
            st.session_state.der_sT = random.choice([1050,1150,1080,950,900])
            st.session_state.der_lot = random.choice([100,200,500])
            st.session_state.der_lots = random.choice([2,3,5])
            st.session_state.der_type = "payoff_long"
        else:
            st.session_state.der_beta = random.choice([1.2,1.4,1.6,0.8])
            st.session_state.der_port = random.choice([5000000,10000000,20000000])
            st.session_state.der_f_idx = random.choice([20000,22000,24000])
            st.session_state.der_type = "beta_hedge"
        st.session_state.der_quiz_gen = True

    qtype = st.session_state.der_type
    if qtype == "forward":
        s0=st.session_state.der_s0; r=st.session_state.der_r; T=st.session_state.der_T
        correct = s0 * np.exp(r/100 * T)
        st.markdown(f"**Find Fair Forward Price:**\nS₀=₹{s0}, r={r}%, T={T}yr (no income, continuous)")
    elif qtype == "payoff_long":
        f0=st.session_state.der_f0; sT=st.session_state.der_sT
        lot=st.session_state.der_lot; lots=st.session_state.der_lots
        correct = (sT - f0) * lot * lots
        st.markdown(f"**Long Futures Payoff:**\nEntry F₀=₹{f0}, Expiry ST=₹{sT}, Lot={lot}, Contracts={lots}")
    else:
        beta=st.session_state.der_beta; port=st.session_state.der_port
        f_idx=st.session_state.der_f_idx
        correct = abs((0 - beta) * port / (f_idx * 25))
        st.markdown(f"**Full Beta Hedge (β→0):**\nβ={beta}, Portfolio=₹{port:,}, Index Futures=₹{f_idx}, Lot=25")

    ans = st.number_input("Your Answer", value=0.0, key="der_quiz_ans")
    if st.button("Submit"):
        if abs(ans - correct) < max(1, abs(correct) * 0.02):
            st.success(f"✅ Correct! = {round(correct, 4)}")
            st.balloons()
        else:
            st.error(f"❌ Answer = {round(correct, 4)}")

# =========================================================
elif menu == "Excel Formula Trainer":
    st.header("📊 Excel Formula Trainer")
    problems_ex = {
        "Forward Price (Continuous)": {
            "desc": "S₀=₹1000, r=8%, T=0.5yr, d=0%",
            "fn": "EXP", "answer": "=1000*EXP(0.08*0.5)",
            "hint": "=S0*EXP((r-d)*T)"
        },
        "Forward Price (Simple)": {
            "desc": "S₀=₹1000, r=8%, T=0.5yr",
            "fn": "=", "answer": "=1000*(1+0.08*0.5)",
            "hint": "=S0*(1+(r-d)*T)"
        },
        "Long Futures Payoff": {
            "desc": "F₀=1050, ST=1120, Lot=200, Contracts=3",
            "fn": "=", "answer": "=(1120-1050)*200*3",
            "hint": "=(ST-F0)*Lot*Contracts"
        },
        "Short Futures Payoff": {
            "desc": "F₀=1050, ST=980, Lot=200, Contracts=3",
            "fn": "=", "answer": "=(1050-980)*200*3",
            "hint": "=(F0-ST)*Lot*Contracts"
        },
        "Beta Hedge Contracts": {
            "desc": "β=1.4, Portfolio=₹1Cr, F₀=22000, Lot=25, Target β=0",
            "fn": "=", "answer": "=ABS((0-1.4)*10000000/(22000*25))",
            "hint": "=ABS((Beta_T-Beta_P)*Portfolio/(F0*Lot))"
        },
        "Currency Forward (IRP)": {
            "desc": "Spot=83.5, r_India=7%, r_US=5.3%, T=0.25yr",
            "fn": "EXP", "answer": "=83.5*EXP((0.07-0.053)*0.25)",
            "hint": "=Spot*EXP((r_domestic-r_foreign)*T)"
        },
    }
    sel = st.selectbox("Choose Problem", list(problems_ex.keys()))
    prob = problems_ex[sel]
    st.markdown(f"**Problem:** {prob['desc']}")
    st.info(f"💡 Hint: `{prob['hint']}`")
    user_inp = st.text_input("Enter Excel Formula")
    if st.button("Validate"):
        if user_inp.startswith("=") or prob["fn"].upper() in user_inp.upper():
            st.success(f"✅ Reference: `{prob['answer']}`")
        else:
            st.error(f"Start with = and use {prob['fn']}")
    if st.checkbox("Show Answer"):
        st.code(prob["answer"], language="excel")

# =========================================================
elif menu == "Formula Cheat Sheet":
    st.header("📘 Derivatives — Forwards & Futures Formula Cheat Sheet")
    formulas = """
DERIVATIVES: FORWARDS & FUTURES — COMPLETE FORMULA REFERENCE
=============================================================

FORWARD PRICING (COST OF CARRY)
─────────────────────────────────────────────────────────────
1. No Income Asset (Gold, Currency):
   F₀ = S₀ × e^(rT)
   Simple: F₀ = S₀ × (1 + rT)

2. Known Cash Income (Dividend):
   F₀ = (S₀ - I) × e^(rT)
   I = PV of dividends during contract life

3. Known Yield (Index / Currency):
   F₀ = S₀ × e^((r-q)T)     [q = dividend yield / foreign rate]

4. Commodity (with Storage):
   F₀ = (S₀ + U) × e^(rT)   [U = PV of storage cost]

5. Commodity (with Convenience Yield):
   F₀ = (S₀ + U) × e^(rT) - Y

PAYOFFS AT EXPIRY
─────────────────────────────────────────────────────────────
6. Long Forward/Futures:
   Payoff = (ST - F₀) × Lot Size × Contracts

7. Short Forward/Futures:
   Payoff = (F₀ - ST) × Lot Size × Contracts

BASIS & CONVERGENCE
─────────────────────────────────────────────────────────────
8. Basis = Futures Price - Spot Price   (or Spot - Futures)
9. At expiry: Basis → 0 (convergence)
10. Basis risk = uncertainty in basis at hedge termination

HEDGING
─────────────────────────────────────────────────────────────
11. Optimal Hedge Ratio:
    h* = ρ × σ_S / σ_F

12. Optimal Contracts:
    N* = h* × (Q_A / Q_F)

13. Hedge Effectiveness = ρ²  (coefficient of determination)

BETA HEDGING (EQUITY)
─────────────────────────────────────────────────────────────
14. Full Beta Hedge (β → 0):
    N* = β_P × P / (F₀ × L)   [Sell these contracts]

15. Change Beta from β_P to β_T:
    N* = (β_T - β_P) × P / (F₀ × L)
    N* < 0: Sell futures | N* > 0: Buy futures

DURATION HEDGING (BONDS)
─────────────────────────────────────────────────────────────
16. Duration Hedge:
    N* = (D_T - D_P) × P / (D_F × F₀)

MARKING TO MARKET
─────────────────────────────────────────────────────────────
17. Daily MTM P&L (Long):  (F_today - F_prev) × Lot × Contracts
18. Daily MTM P&L (Short): (F_prev - F_today) × Lot × Contracts
19. Margin call: When balance < Maintenance Margin
    Top up to Initial Margin level

CURRENCY FORWARDS (INTEREST RATE PARITY)
─────────────────────────────────────────────────────────────
20. Covered Interest Rate Parity:
    F₀ = S₀ × e^((r_d - r_f)T)

21. Forward Premium (Annual):
    = (F₀ - S₀)/S₀ × 365/days × 100

ARBITRAGE CONDITIONS
─────────────────────────────────────────────────────────────
22. Cash & Carry Arbitrage (Futures overpriced):
    If F₀ > S₀×e^(rT) + TC:
    Buy spot + Short futures → Risk-free profit

23. Reverse Cash & Carry (Futures underpriced):
    If F₀ < S₀×e^(rT) - TC:
    Short spot + Long futures → Risk-free profit

KEY RELATIONSHIPS
─────────────────────────────────────────────────────────────
- Long futures: Profit when ST > F₀
- Short futures: Profit when ST < F₀
- Contango: F₀ > S₀ (upward sloping futures curve)
- Backwardation: F₀ < S₀ (downward sloping curve)
- Higher r → Higher F₀
- Higher dividend yield → Lower F₀
- At expiry: F_T = S_T (convergence)
- Leverage = Contract Value / Margin Required
=============================================================
"""
    st.text_area("Formula Reference", formulas, height=700)
    st.download_button("📥 Download", data=formulas,
                       file_name="Derivatives_Forwards_Futures_Formulas.txt")

# =========================================================
elif menu == "Common Student Mistakes":
    st.header("⚠️ Common Student Mistakes in Forwards & Futures")
    mistakes = pd.DataFrame({
        "Mistake": [
            "Forward price = Expected future spot price",
            "Using simple interest instead of continuous",
            "Forgetting dividend yield reduces F₀",
            "Long payoff = F₀ - ST (WRONG — reversed)",
            "Hedge ratio h* = ρ × σ_F/σ_S (WRONG — inverted)",
            "Beta hedge N*: forgetting to SELL (short) futures",
            "MTM P&L for short: using (Today - Prev) not (Prev - Today)",
            "Basis = Spot - Futures always",
            "Convergence means futures price equals fair value at expiry",
            "Currency forward: INR/USD vs USD/INR convention confusion",
        ],
        "Correct Approach": [
            "F₀ = S₀×e^(rT) — cost of carry, NOT forecast. Forward price ≠ expected spot.",
            "Use F₀ = S₀×e^(rT) for continuous. Simple: F₀=S₀(1+rT). Exam context matters.",
            "F₀ = S₀×e^((r-d)T). Dividend reduces forward price (income to holder lowers carry cost).",
            "Long payoff = ST - F₀. Short payoff = F₀ - ST. Long benefits from price rise.",
            "h* = ρ × σ_S/σ_F (spot in numerator, futures in denominator). Remember: S over F.",
            "β_P > β_T means SELL futures. N* = (β_T-β_P)×P/(F₀×L). If N*<0: SELL contracts.",
            "Short MTM = (F_prev - F_today)×L×N. Short profits when price falls — reverse of long.",
            "Basis definition varies: can be F-S or S-F. At expiry, basis ALWAYS = 0 (convergence).",
            "Convergence means F_T = S_T (futures = spot at expiry), not fair value.",
            "In India: USD/INR means ₹ per USD. If INR weakens, USD/INR rate RISES.",
        ]
    })
    st.table(mistakes)

    st.warning("""
**Top 5 Exam Traps:**
1. Long payoff = ST - F₀ (NOT F₀ - ST)
2. h* = ρ × σ_S/σ_F (S over F, NOT F over S)
3. Dividend yield REDUCES forward price (not increases)
4. Beta hedge N*: negative N* means SELL futures
5. Forward price ≠ expected future spot price
""")

# =========================================================
elif menu == "Advanced Quiz Bank":
    st.header("📝 Advanced Quiz Bank")
    level = st.selectbox("Difficulty", ["Beginner", "Intermediate", "Advanced"])

    if level == "Beginner":
        st.markdown("""
**Problem:** Nifty spot = 22,000. Risk-free rate = 7%. Dividend yield = 1.5%.
Days to expiry = 30.
(a) Fair Nifty futures price (continuous)
(b) If actual futures = 22,200 — overpriced or underpriced?
(c) What arbitrage strategy applies?
""")
        s0=22000; r=7; d=1.5; T=30/365
        fair = s0 * np.exp((r/100-d/100)*T)
        actual = 22200
        c1,c2=st.columns(2)
        c1.number_input("(a) Fair Futures Price",value=0.0,step=0.1,key="aqb_beg_f")
        choice=c2.radio("(b) Actual 22200 is:",["Overpriced","Underpriced","Fairly priced"])
        strategy=st.radio("(c) Strategy:",["Cash & Carry Arbitrage","Reverse Cash & Carry","No arbitrage possible"])
        if st.button("Evaluate",key="beg_btn"):
            a1=st.session_state.aqb_beg_f
            correct_c = "Overpriced" if actual > fair else "Underpriced"
            correct_s = "Cash & Carry Arbitrage" if actual > fair else "Reverse Cash & Carry"
            if abs(a1-fair)<1 and choice==correct_c and strategy==correct_s:
                st.success(f"✅ Fair={round(fair,2)}, {correct_c}, {correct_s}")
                st.balloons()
            else:
                st.error(f"Fair={round(fair,2)} | {correct_c} | {correct_s}")

    elif level == "Intermediate":
        st.markdown("""
**Problem:** Portfolio β=1.5, value=₹2 Crore.
Nifty futures = 22,500, Lot=25.

(a) Contracts to fully hedge (β→0)
(b) If we want β=0.8 instead of 0, contracts?
(c) Should we BUY or SELL for both?
""")
        beta_p=1.5; port=20000000; f0_q=22500; lot_q=25
        n_full=abs((0-beta_p)*port/(f0_q*lot_q))
        n_partial=abs((0.8-beta_p)*port/(f0_q*lot_q))
        c1,c2,c3=st.columns(3)
        c1.number_input("(a) Contracts (β→0)",value=0.0,step=0.1,key="aqb_int_n1")
        c2.number_input("(b) Contracts (β→0.8)",value=0.0,step=0.1,key="aqb_int_n2")
        c3a=st.radio("(c) Action:",[
            "Both: SELL futures",
            "Both: BUY futures",
            "Full hedge: SELL; Partial: BUY"])
        if st.button("Evaluate",key="int_btn"):
            a1=st.session_state.aqb_int_n1; a2=st.session_state.aqb_int_n2
            if abs(a1-n_full)<0.5 and abs(a2-n_partial)<0.5 and c3a=="Both: SELL futures":
                st.success(f"✅ N(full)={round(n_full,2)}, N(partial)={round(n_partial,2)}, Both SELL")
                st.balloons()
            else:
                st.error(f"N(full)={round(n_full,2)} | N(partial)={round(n_partial,2)} | Both SELL")

    elif level == "Advanced":
        st.markdown("""
**Problem:** Commodity hedge:
- Exporter holds 50,000 kg of soybeans
- Current spot = ₹4,500/quintal (1 quintal = 100kg)
- Soybean futures = ₹4,600/quintal, Lot = 10 MT (10,000 kg)
- Correlation ρ = 0.88, σ_S = 0.02, σ_F = 0.016

(a) Optimal hedge ratio h*
(b) Optimal number of contracts N*
(c) If spot falls to ₹4,200 and futures to ₹4,290 at expiry, net price received?
""")
        rho=0.88; sig_s=0.02; sig_f=0.016
        q_a=50000; q_f_kg=10000
        h_star=rho*sig_s/sig_f
        n_star=h_star*q_a/q_f_kg
        # Net price: spot loss + futures gain
        s0_c=4500/100; sT_c=4200/100; f0_c=4600/100; fT_c=4290/100
        spot_receipt=sT_c*50000
        futures_gain=(f0_c-fT_c)*n_star*q_f_kg
        net_receipt=spot_receipt+futures_gain
        net_per_unit=net_receipt/50000
        c1,c2,c3=st.columns(3)
        c1.number_input("(a) h*",value=0.0,step=0.01,key="aqb_adv_h")
        c2.number_input("(b) N*",value=0.0,step=0.1,key="aqb_adv_n")
        c3.number_input("(c) Net price/kg (₹)",value=0.0,step=0.1,key="aqb_adv_p")
        if st.button("Evaluate",key="adv_btn"):
            a1=st.session_state.aqb_adv_h;a2=st.session_state.aqb_adv_n;a3=st.session_state.aqb_adv_p
            if abs(a1-h_star)<0.01 and abs(a2-n_star)<0.1 and abs(a3-net_per_unit)<0.5:
                st.success(f"✅ h*={round(h_star,4)}, N*={round(n_star,2)}, Net=₹{round(net_per_unit,2)}/kg")
                st.balloons()
            else:
                st.error(f"h*={round(h_star,4)} | N*={round(n_star,2)} | Net=₹{round(net_per_unit,2)}/kg")

# =========================================================
elif menu == "Progress Tracker":
    st.header("📈 Progress Tracker")
    if "der_completed" not in st.session_state: st.session_state.der_completed=[]
    if "der_scores" not in st.session_state: st.session_state.der_scores=[]
    all_modules=[
        "Forward Contracts","Forward Pricing — Cost of Carry",
        "Futures Contracts","Futures Pricing","Basis & Convergence",
        "Marking to Market & Margins","Payoff Diagrams","Hedging with Futures",
        "Cross Hedge & Hedge Ratio","Beta Hedging (Equity Portfolio)",
        "Duration Hedging (Bond Portfolio)","Speculation with Futures",
        "Arbitrage with Futures","Stock Index Futures",
        "Currency Forwards & Futures","Commodity Futures",
        "Interest Rate Futures","Backwardation vs Contango","Forwards vs Futures",
        "Indian Derivatives Market"
    ]
    selected=st.multiselect("Mark completed:",all_modules,default=st.session_state.der_completed)
    st.session_state.der_completed=selected
    col1,col2=st.columns(2)
    with col1: topic=st.selectbox("Quiz Topic",["Forward Pricing","Payoff","Hedging","Beta/Duration","Arbitrage","Currency"])
    with col2: score=st.number_input("Score (%)",0,100,75,key="der_score_inp")
    if st.button("Log Score"):
        st.session_state.der_scores.append({"topic":topic,"score":score})
        st.success("Logged!")
    n_done=len(selected);n_total=len(all_modules)
    st.metric("Modules Completed",f"{n_done}/{n_total}")
    st.progress(n_done/n_total)
    if st.session_state.der_scores:
        avg=sum(s["score"] for s in st.session_state.der_scores)/len(st.session_state.der_scores)
        st.metric("Average Score",f"{round(avg,1)}%")
    if n_done==n_total:
        st.success("🏆 All modules complete!")
        st.balloons()

# =========================================================
elif menu == "Case-Based Learning":
    st.header("📚 Case Study: Hedging with Nifty Futures — Mutual Fund")
    st.markdown("""
## Background

**XYZ Equity Fund** manages a ₹500 Crore equity portfolio with a beta of 1.2
against the Nifty 50 index. The fund manager is concerned about near-term market
volatility due to an upcoming election result and wants to **reduce beta to 0.5**
temporarily using Nifty 50 futures.
""")

    st.subheader("Given Data")
    col1, col2 = st.columns(2)
    with col1:
        port_val = 500  # Crore
        beta_curr = 1.2
        beta_target = 0.5
        nifty_fut = 22000
        lot = 25
        st.metric("Portfolio Value", "₹500 Crore")
        st.metric("Current Beta", 1.2)
        st.metric("Target Beta", 0.5)
    with col2:
        st.metric("Nifty Futures Price", "₹22,000")
        st.metric("Lot Size", 25)
        st.metric("Contract Value", f"₹{22000*25:,}")

    st.subheader("Step 1: Calculate N*")
    n_star = (beta_target - beta_curr) * port_val * 1e7 / (nifty_fut * lot)
    st.latex(f"N^* = ({beta_target} - {beta_curr}) \\times \\frac{{500 \\times 10^7}}{{{nifty_fut} \\times {lot}}} = {round(n_star,2)}")
    st.error(f"**Sell {abs(round(n_star,0)):.0f} Nifty Futures contracts**")

    st.subheader("Step 2: Verify Hedge")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Scenario: Market falls 10%**")
        port_loss_unhedged = -beta_curr * 10 * port_val / 100
        port_loss_hedged_target = -beta_target * 10 * port_val / 100
        futures_gain = abs(n_star) * lot * (nifty_fut * 0.10)
        net_hedged = port_loss_unhedged * 1e7 + futures_gain
        st.metric("Portfolio Loss (Unhedged)", f"₹{round(-port_loss_unhedged,2)} Cr")
        st.metric("Futures Gain", f"₹{round(futures_gain/1e7,2)} Cr")
        st.metric("Net Position", f"₹{round(net_hedged/1e7,2)} Cr")
    with col2:
        st.markdown("**Scenario: Market rises 10%**")
        port_gain_unhedged = beta_curr * 10 * port_val / 100
        futures_loss = abs(n_star) * lot * (nifty_fut * 0.10)
        net_long = port_gain_unhedged * 1e7 - futures_loss
        st.metric("Portfolio Gain (Unhedged)", f"₹{round(port_gain_unhedged,2)} Cr")
        st.metric("Futures Loss", f"₹{round(futures_loss/1e7,2)} Cr")
        st.metric("Net Position", f"₹{round(net_long/1e7,2)} Cr")

    st.subheader("Step 3: Cost of Hedge")
    days_hedge = st.number_input("Hedge duration (days)", value=30.0)
    rf_daily = 7/365/100
    cost_of_carry_hedge = abs(n_star) * lot * nifty_fut * rf_daily * days_hedge

    st.info(f"""
**Transaction Costs:**
- Brokerage (NSE): ~₹20 per crore of turnover
- STT on sell side: 0.01%
- Exchange + SEBI charges: ~₹5 per crore
- **Opportunity cost of carry (implicit):** ~₹{round(cost_of_carry_hedge/1e7,2)} Cr

**Exit Strategy:**
- Close futures position after election results
- Beta reverts to 1.2 automatically on closure
- No need to sell actual portfolio stocks
""")

    st.subheader("Key Lessons")
    lessons = [
        "**Futures hedge doesn't require selling the portfolio** — just short index futures",
        "**Beta hedge is temporary** — easy to exit by closing futures position",
        "**N* = (β_T - β_P) × P / (F₀ × L)** — negative N* means SELL",
        "**Cost of hedge** = implicit cost (bid-ask + STT + carry) — small vs portfolio protection",
        "**Basis risk** — if portfolio beta changes or basis doesn't converge, hedge is imperfect",
        "**India SEBI rule** — institutional hedgers must hold underlying in demat (SEBI long/short position rules)",
    ]
    for l in lessons:
        st.markdown(f"- {l}")
