"""Quantitative Financial Analytics Engine: Markowitz Frontier, CAPM/WACC & DCF.

Reproduces and extends verified MBA Financial Analytics Excel models:
    1. 2-Asset Markowitz Efficient Frontier (Nifty 50 + Gold, 21-year monthly data)
    2. CAPM Cost of Equity (Ke), After-Tax Cost of Debt (Kd), and WACC (3 Corporate Cases)
    3. 5-Year Discounted Cash Flow (DCF) Valuation + WACC x Terminal Growth Sensitivity Grid
"""

from __future__ import annotations

import math
from typing import Any, Dict, List

# Verified 21-year Nifty 50 & Gold parameters from Excel RRI / STDEV.P / COVARIANCE.P
NIFTY_GOLD_PARAMS_21YR: Dict[str, float] = {
    "nifty_annual_return": 0.128200,      # 12.82% CAGR over 21 years
    "gold_annual_return": 0.113907,       # 11.39% CAGR over 21 years
    "nifty_monthly_sd": 0.059675,         # 5.97% monthly volatility
    "gold_monthly_sd": 0.048450,          # 4.84% monthly volatility
    "monthly_covariance": 0.00052772,     # 5.28e-4 monthly covariance
    "correlation_r": 0.182522,            # +0.1825 low correlation -> strong diversification
    "risk_free_rate_annual": 0.0650,      # 6.50% India 10Y benchmark proxy
}

# Verified Corporate Finance CAPM / WACC cases from WACC.xlsx & Financial Modelling.xlsx
WACC_CASES_VERIFIED: List[Dict[str, Any]] = [
    {
        "case_id": "Case 1 (GCP Balanced Capital)",
        "equity_cr": 600.0,
        "debt_cr": 300.0,
        "rf": 0.06,
        "rm": 0.12,
        "beta": 1.2,
        "interest_rate": 0.10,
        "tax_rate": 0.30,
    },
    {
        "case_id": "Case 2 (High-Beta Growth Firm)",
        "equity_cr": 100.0,
        "debt_cr": 35.0,
        "rf": 0.05,
        "rm": 0.16,
        "beta": 1.8,
        "interest_rate": 0.12,
        "tax_rate": 0.40,
    },
    {
        "case_id": "Case 3 (Leveraged Industrial)",
        "equity_cr": 240.0,
        "debt_cr": 350.0,
        "rf": 0.07,
        "rm": 0.18,
        "beta": 2.5,
        "interest_rate": 0.13,
        "tax_rate": 0.30,
    },
]


# Compute expected return, volatility, and Sharpe ratio for a given Nifty/Gold allocation; lower risk than either standalone asset proves diversification.
def compute_portfolio_metrics(
    w_nifty: float,
    params: Dict[str, float] = NIFTY_GOLD_PARAMS_21YR,
) -> Dict[str, float]:
    if not 0.0 <= w_nifty <= 1.0:
        raise ValueError("w_nifty must be between 0.0 and 1.0 (long-only constraint).")
    w_gold = 1.0 - w_nifty
    r_n = params["nifty_annual_return"]
    r_g = params["gold_annual_return"]
    s_n = params["nifty_monthly_sd"]
    s_g = params["gold_monthly_sd"]
    cov = params["monthly_covariance"]
    rf = params["risk_free_rate_annual"]

    exp_ret = w_nifty * r_n + w_gold * r_g
    monthly_var = (w_nifty ** 2) * (s_n ** 2) + (w_gold ** 2) * (s_g ** 2) + 2.0 * w_nifty * w_gold * cov
    monthly_sd = math.sqrt(max(0.0, monthly_var))
    annual_sd = monthly_sd * math.sqrt(12.0)
    sharpe = (exp_ret - rf) / annual_sd if annual_sd > 0 else 0.0

    return {
        "w_nifty_pct": round(w_nifty * 100.0, 2),
        "w_gold_pct": round(w_gold * 100.0, 2),
        "expected_return_pct": round(exp_ret * 100.0, 3),
        "monthly_risk_pct": round(monthly_sd * 100.0, 3),
        "annual_risk_pct": round(annual_sd * 100.0, 3),
        "sharpe_ratio": round(sharpe, 4),
    }


# Generate the full 2-asset Markowitz frontier across 0%..100% Nifty weights; upper arc identifies efficient risk-return trade-offs.
def compute_efficient_frontier(
    steps: int = 41,
    params: Dict[str, float] = NIFTY_GOLD_PARAMS_21YR,
) -> List[Dict[str, float]]:
    if steps < 5:
        raise ValueError("steps must be >= 5.")
    return [compute_portfolio_metrics(i / (steps - 1), params) for i in range(steps)]


# Solve closed-form Global Minimum Variance (GMV) and grid-optimal Max Sharpe portfolios; GMV cuts monthly volatility by ~31.6% vs. 100% Nifty.
def find_gmv_and_max_sharpe(params: Dict[str, float] = NIFTY_GOLD_PARAMS_21YR) -> Dict[str, Dict[str, float]]:
    s_n2 = params["nifty_monthly_sd"] ** 2
    s_g2 = params["gold_monthly_sd"] ** 2
    cov = params["monthly_covariance"]
    denom = s_n2 + s_g2 - 2.0 * cov
    w_gmv = max(0.0, min(1.0, (s_g2 - cov) / denom)) if denom > 0 else 0.5

    grid = compute_efficient_frontier(steps=201, params=params)
    best_sharpe = max(grid, key=lambda row: row["sharpe_ratio"])
    return {
        "gmv_portfolio": compute_portfolio_metrics(w_gmv, params),
        "max_sharpe_portfolio": best_sharpe,
        "nifty_only": compute_portfolio_metrics(1.0, params),
        "gold_only": compute_portfolio_metrics(0.0, params),
    }


# Calculate CAPM Cost of Equity (Ke), After-Tax Cost of Debt (Kd), and WACC; output sets the exact hurdle rate for corporate valuation.
def compute_capm_wacc(
    equity_cr: float,
    debt_cr: float,
    rf: float,
    rm: float,
    beta: float,
    interest_rate: float,
    tax_rate: float,
) -> Dict[str, float]:
    total_cap = equity_cr + debt_cr
    if total_cap <= 0:
        raise ValueError("Total capital (equity + debt) must be strictly positive.")
    if not 0.0 <= tax_rate < 1.0:
        raise ValueError("tax_rate must be in [0, 1).")

    we = equity_cr / total_cap
    wd = debt_cr / total_cap
    ke = rf + beta * (rm - rf)
    kd = interest_rate * (1.0 - tax_rate)
    wacc = we * ke + wd * kd

    return {
        "total_capital_cr": round(total_cap, 2),
        "weight_equity_pct": round(we * 100.0, 2),
        "weight_debt_pct": round(wd * 100.0, 2),
        "cost_of_equity_pct": round(ke * 100.0, 2),
        "after_tax_cost_of_debt_pct": round(kd * 100.0, 2),
        "wacc_pct": round(wacc * 100.0, 2),
    }


# Project 5-year Free Cash Flows and Gordon Growth Terminal Value; output yields intrinsic Enterprise & Equity Value per share.
def compute_dcf_valuation(
    base_fcff_cr: float = 120.0,
    fcff_growth_rate: float = 0.12,
    wacc: float = 0.1113,
    terminal_growth: float = 0.045,
    net_debt_cr: float = 200.0,
    shares_cr: float = 2.0,
    years: int = 5,
) -> Dict[str, Any]:
    if wacc <= terminal_growth:
        raise ValueError("WACC must strictly exceed terminal_growth for finite Terminal Value.")
    if base_fcff_cr <= 0 or shares_cr <= 0:
        raise ValueError("base_fcff_cr and shares_cr must be strictly positive.")

    schedule: List[Dict[str, float]] = []
    pv_fcff_sum = 0.0
    fcff = base_fcff_cr
    for t in range(1, years + 1):
        fcff = fcff * (1.0 + fcff_growth_rate)
        df = 1.0 / ((1.0 + wacc) ** t)
        pv = fcff * df
        pv_fcff_sum += pv
        schedule.append(
            {
                "year": float(t),
                "projected_fcff_cr": round(fcff, 2),
                "discount_factor": round(df, 4),
                "pv_fcff_cr": round(pv, 2),
            }
        )

    terminal_val = (fcff * (1.0 + terminal_growth)) / (wacc - terminal_growth)
    pv_terminal = terminal_val / ((1.0 + wacc) ** years)
    enterprise_val = pv_fcff_sum + pv_terminal
    equity_val = enterprise_val - net_debt_cr
    intrinsic_per_share = equity_val / shares_cr

    return {
        "schedule": schedule,
        "pv_explicit_fcff_cr": round(pv_fcff_sum, 2),
        "terminal_value_cr": round(terminal_val, 2),
        "pv_terminal_value_cr": round(pv_terminal, 2),
        "terminal_share_of_ev_pct": round((pv_terminal / enterprise_val) * 100.0, 2),
        "enterprise_value_cr": round(enterprise_val, 2),
        "equity_value_cr": round(equity_val, 2),
        "intrinsic_value_per_share_inr": round(intrinsic_per_share, 2),
    }


# Build a 2D WACC x Terminal Growth valuation sensitivity table; wide dispersion highlights how strongly DCF depends on discount-rate assumptions.
def compute_dcf_sensitivity_grid(
    base_fcff_cr: float = 120.0,
    fcff_growth_rate: float = 0.12,
    wacc_values: List[float] | None = None,
    g_values: List[float] | None = None,
    net_debt_cr: float = 200.0,
    shares_cr: float = 2.0,
) -> List[Dict[str, Any]]:
    wacc_list = wacc_values or [0.095, 0.105, 0.1113, 0.120, 0.130]
    g_list = g_values or [0.035, 0.040, 0.045, 0.050, 0.055]
    rows: List[Dict[str, Any]] = []
    for w in wacc_list:
        row: Dict[str, Any] = {"WACC": f"{w * 100:.2f}%"}
        for g in g_list:
            if w > g:
                val = compute_dcf_valuation(base_fcff_cr, fcff_growth_rate, w, g, net_debt_cr, shares_cr)
                row[f"g={g * 100:.1f}%"] = val["intrinsic_value_per_share_inr"]
            else:
                row[f"g={g * 100:.1f}%"] = None
        rows.append(row)
    return rows


if __name__ == "__main__":
    opt = find_gmv_and_max_sharpe()
    print("GMV Portfolio:", opt["gmv_portfolio"])
    print("Max Sharpe Portfolio:", opt["max_sharpe_portfolio"])
    for c in WACC_CASES_VERIFIED:
        print(c["case_id"], "->", compute_capm_wacc(**{k: v for k, v in c.items() if k != "case_id"}))
    print("Base DCF (GCP WACC 11.13%):", {k: v for k, v in compute_dcf_valuation().items() if k != "schedule"})
