"""Interactive Quantitative Finance Terminal: Markowitz Frontier, CAPM/WACC & DCF."""

from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.quant_finance_engine import (
    NIFTY_GOLD_PARAMS_21YR,
    WACC_CASES_VERIFIED,
    compute_capm_wacc,
    compute_dcf_sensitivity_grid,
    compute_dcf_valuation,
    compute_efficient_frontier,
    compute_portfolio_metrics,
    find_gmv_and_max_sharpe,
)

st.set_page_config(
    page_title="Quant Finance Suite | Markowitz Frontier, WACC & DCF",
    page_icon="💹",
    layout="wide",
    initial_sidebar_state="expanded",
)

NAVY = "#1D4ED8"
TEAL = "#0D9488"
AMBER = "#D97706"
RED = "#DC2626"

opt = find_gmv_and_max_sharpe(NIFTY_GOLD_PARAMS_21YR)
gmv = opt["gmv_portfolio"]
max_sh = opt["max_sharpe_portfolio"]

with st.sidebar:
    st.title("💹 Quant Finance")
    st.caption("Markowitz Portfolio Optimization, CAPM/WACC & DCF Valuation")
    st.divider()
    w_nifty_pct = st.slider("Custom Portfolio Nifty 50 Weight (%)", 0, 100, 40, step=5)
    st.caption(f"Gold Weight: {100 - w_nifty_pct}% (Long-only)")
    st.divider()
    st.info(
        "Calibrated to verified 21-year Nifty 50 & Gold historical return/covariance "
        "parameters and corporate finance CAPM/WACC models."
    )
    st.caption("Role: Individual Project (MBA Financial Analytics)")

st.title("Quantitative Financial Analytics Suite: Efficient Frontier, CAPM/WACC & DCF")
st.caption("2-Asset Markowitz Portfolio Optimization (Nifty 50 + Gold, 21-Year Series) & Corporate Valuation Modeling")

k1, k2, k3, k4 = st.columns(4)
k1.metric(
    "Nifty–Gold Correlation (r)",
    f"+{NIFTY_GOLD_PARAMS_21YR['correlation_r']:.4f}",
    "Low correlation -> high diversification",
    help="21-year return correlation between Nifty 50 and Gold; low correlation enables strong risk reduction when blended.",
)
k2.metric(
    "GMV Portfolio Risk (Monthly)",
    f"{gmv['monthly_risk_pct']:.2f}%",
    f"{gmv['w_nifty_pct']:.0f}% Nifty / {gmv['w_gold_pct']:.0f}% Gold",
    help="Global Minimum Variance blend cuts monthly volatility 31.6% vs. holding 100% Nifty 50 (5.97%).",
)
k3.metric(
    "Max Sharpe Portfolio",
    f"{max_sh['sharpe_ratio']:.3f}",
    f"{max_sh['expected_return_pct']:.2f}% Ret | {max_sh['w_nifty_pct']:.0f}% Nifty",
    help="Allocation earning the highest excess return above the 6.5% risk-free rate per unit of volatility.",
)
k4.metric(
    "GCP Verified WACC (Case 1)",
    "11.13%",
    "Ke 13.20% | Kd 7.00% (67/33 Mix)",
    help="Weighted Average Cost of Capital blending equity and after-tax debt hurdle rates.",
)

with st.expander("Quick Guide: How to Use This Terminal & Key Concepts Explained", expanded=False):
    st.markdown(
        """
        **How to explore this valuation terminal:**
        - **Tab 1 (Efficient Frontier):** Move the **sidebar slider** to test any Nifty 50 / Gold split against the GMV and Max Sharpe portfolios.
        - **Tab 2 (CAPM & WACC):** Enter equity, debt, beta, and tax rate to calculate a company's blended hurdle rate.
        - **Tab 3 (5-Year DCF):** Adjust cash-flow growth, WACC, and terminal growth (`g`) to view intrinsic value per share and a `5 × 5` sensitivity grid.
        - **Tab 4 (Corporate Cases):** Review three verified capital-structure benchmarks from corporate finance models.

        **Key concepts in plain English:**
        - **Efficient Frontier & GMV:** Shows the best return achievable for every level of risk; GMV is the single lowest-volatility mix.
        - **Sharpe Ratio:** Excess return earned per unit of risk—higher means a more efficient risk-return trade-off.
        - **CAPM & WACC:** Estimates shareholder return expectations (CAPM) and blends them with after-tax debt cost (WACC) to set the hurdle rate.
        - **DCF Valuation:** Discounts future Free Cash Flows (`FCFF`) to present value to estimate intrinsic equity value per share.
        """
    )

st.divider()

tab1, tab2, tab3, tab4 = st.tabs(
    [
        "1. Markowitz Efficient Frontier",
        "2. CAPM & WACC Modeler",
        "3. 5-Year DCF & Sensitivity",
        "4. Verified Corporate Cases",
    ]
)

# --- TAB 1: Markowitz Efficient Frontier ---
with tab1:
    st.caption(
        "What this view shows: Traces all Nifty 50 + Gold blends (0%–100%) so you can compare your custom allocation (red dot) against the lowest-risk (GMV) and best risk-adjusted (Max Sharpe) portfolios."
    )
    frontier_df = pd.DataFrame(compute_efficient_frontier(steps=41))
    custom = compute_portfolio_metrics(w_nifty_pct / 100.0)

    c1, c2 = st.columns([1.4, 1.0])
    with c1:
        fig_ef = go.Figure()
        fig_ef.add_trace(
            go.Scatter(
                x=frontier_df["monthly_risk_pct"],
                y=frontier_df["expected_return_pct"],
                mode="lines",
                name="Efficient Frontier (0%–100% Nifty)",
                line=dict(color=NAVY, width=3),
            )
        )
        fig_ef.add_trace(
            go.Scatter(
                x=[gmv["monthly_risk_pct"]],
                y=[gmv["expected_return_pct"]],
                mode="markers+text",
                name="GMV Portfolio",
                text=[f"GMV ({gmv['w_nifty_pct']:.0f}% Nifty)"],
                textposition="middle right",
                marker=dict(size=13, color=TEAL, symbol="diamond"),
            )
        )
        fig_ef.add_trace(
            go.Scatter(
                x=[max_sh["monthly_risk_pct"]],
                y=[max_sh["expected_return_pct"]],
                mode="markers+text",
                name="Max Sharpe",
                text=[f"Max Sharpe ({max_sh['w_nifty_pct']:.0f}% Nifty)"],
                textposition="top center",
                marker=dict(size=13, color=AMBER, symbol="star"),
            )
        )
        fig_ef.add_trace(
            go.Scatter(
                x=[custom["monthly_risk_pct"]],
                y=[custom["expected_return_pct"]],
                mode="markers",
                name=f"Your Allocation ({w_nifty_pct}% Nifty)",
                marker=dict(size=14, color=RED),
            )
        )
        fig_ef.update_layout(
            title="2-Asset Markowitz Efficient Frontier (Nifty 50 + Gold, 21-Yr Series)",
            xaxis_title="Portfolio Monthly Risk — Std. Dev (%)",
            yaxis_title="Expected Annualized Return (%)",
            height=430,
            plot_bgcolor="white",
        )
        st.plotly_chart(fig_ef, use_container_width=True)

    with c2:
        st.subheader(f"Your Selected Mix: {w_nifty_pct}% Nifty / {100 - w_nifty_pct}% Gold")
        st.metric(
            "Expected Annual Return",
            f"{custom['expected_return_pct']:.2f}%",
            help="Weighted annualized return of your chosen Nifty 50 / Gold allocation based on 21 years of monthly data.",
        )
        st.metric(
            "Monthly Volatility (σ)",
            f"{custom['monthly_risk_pct']:.2f}%",
            f"Annualized: {custom['annual_risk_pct']:.2f}%",
            help="Standard deviation of portfolio returns—lower values mean smoother month-to-month performance.",
        )
        st.metric(
            "Sharpe Ratio (Rf = 6.5%)",
            f"{custom['sharpe_ratio']:.4f}",
            help="Excess return earned per unit of portfolio risk above a 6.5% risk-free rate; higher is better.",
        )
        st.info(
            f"Blending **{gmv['w_nifty_pct']:.1f}% Nifty 50 + {gmv['w_gold_pct']:.1f}% Gold** cuts monthly risk "
            f"from **5.97%** (100% Nifty) to **{gmv['monthly_risk_pct']:.2f}%** (-31.6% risk reduction) while "
            f"preserving **{gmv['expected_return_pct']:.2f}%** annualized return."
        )

# --- TAB 2: CAPM & WACC ---
with tab2:
    st.subheader("Interactive CAPM Cost of Equity & WACC Calculator")
    st.caption(
        "What this view shows: Calculates Cost of Equity via CAPM, After-Tax Cost of Debt, and the blended WACC hurdle rate for any capital structure."
    )
    wc1, wc2, wc3 = st.columns(3)
    with wc1:
        eq_in = st.number_input("Equity Market Cap (₹ Cr)", 10.0, 50000.0, 600.0, step=50.0)
        dt_in = st.number_input("Debt Market Value (₹ Cr)", 0.0, 50000.0, 300.0, step=50.0)
    with wc2:
        rf_in = st.slider("Risk-Free Rate Rf (%)", 3.0, 10.0, 6.0, step=0.25) / 100.0
        rm_in = st.slider("Expected Market Return Rm (%)", 8.0, 22.0, 12.0, step=0.5) / 100.0
        beta_in = st.slider("Equity Beta (β)", 0.4, 3.0, 1.2, step=0.1)
    with wc3:
        int_in = st.slider("Pre-Tax Cost of Debt (%)", 5.0, 18.0, 10.0, step=0.5) / 100.0
        tax_in = st.slider("Corporate Tax Rate (%)", 15.0, 45.0, 30.0, step=1.0) / 100.0

    w_res = compute_capm_wacc(eq_in, dt_in, rf_in, rm_in, beta_in, int_in, tax_in)
    r1, r2, r3, r4 = st.columns(4)
    r1.metric(
        "Cost of Equity (Ke)",
        f"{w_res['cost_of_equity_pct']:.2f}%",
        f"Weight: {w_res['weight_equity_pct']:.1f}%",
        help="Required return for equity shareholders computed via CAPM: Rf + β × (Rm − Rf).",
    )
    r2.metric(
        "After-Tax Debt (Kd)",
        f"{w_res['after_tax_cost_of_debt_pct']:.2f}%",
        f"Weight: {w_res['weight_debt_pct']:.1f}%",
        help="Effective borrowing cost after interest tax-shield savings: Pre-Tax Cost of Debt × (1 − Tax Rate).",
    )
    r3.metric(
        "Blended WACC",
        f"{w_res['wacc_pct']:.2f}%",
        "Corporate Hurdle Rate",
        help="Weighted Average Cost of Capital—the minimum return a project must beat to create shareholder value.",
    )
    r4.metric(
        "Total Capital",
        f"₹{w_res['total_capital_cr']:,.0f} Cr",
        help="Combined market value of Equity plus Debt used to weight Ke and Kd.",
    )

# --- TAB 3: 5-Year DCF Valuation ---
with tab3:
    st.subheader("5-Year Discounted Cash Flow (DCF) Valuation & Sensitivity Matrix")
    st.caption(
        "What this view shows: Discounts 5 years of projected Free Cash Flow plus a Gordon Growth Terminal Value to estimate intrinsic share price across WACC and terminal growth scenarios."
    )
    dc1, dc2, dc3 = st.columns(3)
    with dc1:
        fcff0 = st.number_input("Base Year FCFF (₹ Cr)", 10.0, 5000.0, 120.0, step=10.0)
        g_exp = st.slider("Explicit 5-Yr FCFF Growth (%)", 2.0, 25.0, 12.0, step=1.0) / 100.0
    with dc2:
        dcf_wacc = st.slider("Discount Rate — WACC (%)", 8.0, 18.0, 11.13, step=0.25) / 100.0
        g_term = st.slider("Terminal Growth Rate g (%)", 2.0, 7.0, 4.5, step=0.25) / 100.0
    with dc3:
        net_d = st.number_input("Net Debt (₹ Cr)", 0.0, 5000.0, 200.0, step=25.0)
        sh_cr = st.number_input("Diluted Shares (Cr)", 0.5, 100.0, 2.0, step=0.5)

    if dcf_wacc <= g_term:
        st.error("WACC must strictly exceed Terminal Growth Rate (g) for a finite Gordon Growth Terminal Value.")
    else:
        dcf = compute_dcf_valuation(fcff0, g_exp, dcf_wacc, g_term, net_d, sh_cr)
        v1, v2, v3, v4 = st.columns(4)
        v1.metric(
            "Enterprise Value",
            f"₹{dcf['enterprise_value_cr']:,.1f} Cr",
            f"Terminal Share: {dcf['terminal_share_of_ev_pct']:.1f}%",
            help="Present value of all future operating cash flows (5-year explicit FCFF + discounted Gordon Growth Terminal Value).",
        )
        v2.metric(
            "Equity Value",
            f"₹{dcf['equity_value_cr']:,.1f} Cr",
            f"Less Net Debt ₹{net_d:,.0f} Cr",
            help="Value attributable to equity shareholders after subtracting Net Debt from Enterprise Value.",
        )
        v3.metric(
            "Intrinsic Value / Share",
            f"₹{dcf['intrinsic_value_per_share_inr']:,.2f}",
            help="Estimated fair value per share (Equity Value divided by diluted share count).",
        )
        v4.metric(
            "PV of 5-Yr FCFF",
            f"₹{dcf['pv_explicit_fcff_cr']:,.1f} Cr",
            help="Present value of the next 5 years of projected Free Cash Flow to the Firm before Terminal Value.",
        )

        st.markdown("#### 5-Year Projected Cash Flow Schedule")
        st.dataframe(pd.DataFrame(dcf["schedule"]), use_container_width=True, hide_index=True)

        st.markdown("#### Intrinsic Value per Share (₹) Sensitivity: WACC × Terminal Growth (g)")
        sens_df = pd.DataFrame(compute_dcf_sensitivity_grid(fcff0, g_exp, net_debt_cr=net_d, shares_cr=sh_cr))
        st.dataframe(sens_df, use_container_width=True, hide_index=True)

# --- TAB 4: Verified Corporate Finance Cases ---
with tab4:
    st.subheader("Verified Corporate Finance CAPM & WACC Benchmarks (from Excel Models)")
    st.caption(
        "What this view shows: Compares three verified corporate capital structures—balanced, high-beta growth, and leveraged industrial—to illustrate how beta and tax shields shape WACC."
    )
    rows = []
    for c in WACC_CASES_VERIFIED:
        res = compute_capm_wacc(**{k: v for k, v in c.items() if k != "case_id"})
        rows.append(
            {
                "Case": c["case_id"],
                "Equity (₹ Cr)": c["equity_cr"],
                "Debt (₹ Cr)": c["debt_cr"],
                "Beta": c["beta"],
                "Ke (%)": res["cost_of_equity_pct"],
                "Kd (%)": res["after_tax_cost_of_debt_pct"],
                "WACC (%)": res["wacc_pct"],
            }
        )
    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
    st.caption("Educational & analytical valuation suite only; not personalized investment advice.")
