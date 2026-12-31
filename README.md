# Quantitative Financial Analytics Suite: Markowitz Efficient Frontier, CAPM/WACC & DCF Valuation

[![Live Interactive Terminal](https://img.shields.io/badge/Streamlit-Quant%20Finance%20Terminal-FF4B4B?logo=streamlit&logoColor=white)](https://quant-finance-efficient-frontier-wacc-dcf.streamlit.app)
[![Notebook](https://img.shields.io/badge/Jupyter-Walkthrough%20Notebook-F37626?logo=jupyter&logoColor=white)](notebooks/quant_finance_modeling_suite.ipynb)
[![Tests](https://img.shields.io/badge/Pytest-Unit%20Tested-0A9EDC?logo=pytest&logoColor=white)](tests/test_quant_finance.py)
[![Domain](https://img.shields.io/badge/Domain-Corporate%20%26%20Quantitative%20Finance-1D4ED8.svg)](#)

> **Live Interactive Terminal:** [Quantitative Financial Analytics Suite](https://quant-finance-efficient-frontier-wacc-dcf.streamlit.app)

A **Corporate & Quantitative Finance Modeling Suite** unifying three core investment and corporate-finance workflows into one reproducible Python engine and interactive Streamlit terminal: (1) **2-Asset Markowitz Portfolio Optimization** on 21 years of **Nifty 50 + Gold** returns, (2) **CAPM Cost of Equity ($K_e$) & WACC** modeling across three verified corporate capital structures, and (3) a **5-Year Free Cash Flow to Firm (FCFF) DCF Valuation** model with a 2D WACC × Terminal Growth sensitivity matrix.

| Project Snapshot | Details |
|---|---|
| **Business Domain** | Portfolio Risk-Return Optimization, Capital Structure & Intrinsic Valuation |
| **Data & Models** | 21-year Nifty 50 & Gold return/covariance series (`r = +0.1825`) · 3 corporate WACC cases · 5-year Gordon Growth DCF |
| **Core Tools** | Python (`pandas`, `plotly`, `streamlit`, `pytest`), Jupyter Notebook, Corporate Finance Excel Benchmarks |
| **Primary Deliverable** | Pure-Python valuation engine (`src/quant_finance_engine.py`), 4 analytical charts, walkthrough notebook, and 4-tab Streamlit Terminal |
| **Key Financial Insight** | Blending **37.5% Nifty 50 / 62.5% Gold** cuts monthly risk by **31.6%** (`5.97% → 4.08%`) while preserving **`11.93%`** annualized return |

---

## 1. Business Context & Problem Statement

Portfolio managers and corporate finance analysts constantly weigh risk against return:
1. **Asset Allocation:** How much downside volatility can a long-only investor eliminate by pairing Indian equities (Nifty 50) with a low-correlation hedge (Gold) without giving up long-term compounding?
2. **Hurdle Rates (WACC):** How do equity beta ($\beta$), debt share, and corporate tax shields shift a company's blended cost of capital?
3. **Valuation Sensitivity (DCF):** How sensitive is intrinsic value per share to small changes in discount rate (`WACC`) and terminal growth (`g`)?

---

## 2. What I Did, How I Did It & Business Impact

- **Built a 21-year Nifty 50 + Gold Markowitz Efficient Frontier:** Quantified the diversification benefit of low asset correlation (`r = +0.1825`), proving that a **Global Minimum Variance (GMV) blend (`37.5%` Nifty / `62.5%` Gold)** slashes monthly volatility by **31.6%** (`5.97% → 4.08%`) while retaining `11.93%` expected return—and a **Max Sharpe blend (`46%` Nifty / `54%` Gold)** delivers a `0.388` Sharpe ratio (`12.05%` return at `4.13%` risk).
- **Engineered a reproducible CAPM & WACC valuation engine:** Consolidated fragmented corporate-finance Excel workbooks into pure Python (`src/quant_finance_engine.py`), verifying three corporate capital-structure cases (`11.13%`, `20.24%`, and `19.43%` WACC) and showing how tax-deductible debt cushions high-beta equity hurdle rates.
- **Constructed a 5-Year FCFF DCF model with 2D sensitivity analysis:** Built a transparent cash-flow schedule combining explicit 5-year Free Cash Flows with a Gordon Growth Terminal Value and a `5 × 5` **WACC × Terminal Growth (`g`)** share-price sensitivity table so decision-makers see valuation ranges rather than a single fragile point estimate.
- **Delivered an interactive 4-tab Streamlit Terminal & automated tests:** Packaged all models into `streamlit_app.py`, wrote a walkthrough notebook ([notebooks/quant_finance_modeling_suite.ipynb](notebooks/quant_finance_modeling_suite.ipynb)), generated 4 publication-grade charts, and added `pytest` mathematical and privacy checks ([tests/test_quant_finance.py](tests/test_quant_finance.py)).

---

## 3. End-to-End Analytical Workflow

```mermaid
flowchart LR
    A["1. Market & Corporate Inputs<br/>21-Yr Nifty 50 & Gold Params<br/>3 Capital Structure Cases"] --> B["2. Markowitz Frontier<br/>41 Weight Blends (0–100%)<br/>GMV & Max Sharpe Solutions"]
    B --> C["3. CAPM & WACC Engine<br/>Ke = Rf + β(Rm − Rf)<br/>After-Tax Kd & Blended WACC"]
    C --> D["4. 5-Yr FCFF DCF<br/>Explicit PV + Terminal Value<br/>WACC × g Sensitivity Grid"]
    D --> E["5. Executive Delivery<br/>4 Charts + Notebook +<br/>4-Tab Streamlit Terminal"]
```

1. **Portfolio Optimization:** Sweeps Nifty/Gold weights from `0%` to `100%` to trace the Markowitz Efficient Frontier and pinpoint GMV and Max Sharpe allocations.
2. **Cost of Capital (CAPM/WACC):** Computes Cost of Equity ($K_e$), After-Tax Cost of Debt ($K_d$), and weighted average hurdle rate across custom or benchmark balance sheets.
3. **DCF Valuation & Sensitivity:** Discounts 5-year projected FCFF and Gordon Growth terminal value, deducts net debt, divides by diluted shares, and outputs a WACC × `g` matrix.
4. **Verification & Interactive Delivery:** Validates math monotonicity and benchmark accuracy via `pytest` and serves interactive controls in `streamlit_app.py`.

---

## 4. Key Concepts Explained Simply

- **Markowitz Efficient Frontier:** The curve of best-possible portfolio mixes that deliver the highest expected return for each level of risk—any mix below the curve is inefficient.
- **Global Minimum Variance (GMV) Portfolio:** The exact asset mix (`37.5%` Nifty / `62.5%` Gold) that achieves the lowest possible portfolio volatility.
- **Sharpe Ratio:** Measures extra return earned above a safe risk-free rate (`6.5%`) per unit of risk taken—higher Sharpe means better risk-adjusted performance.
- **CAPM & WACC:** CAPM estimates what return shareholders demand based on market risk ($\beta$); **WACC** blends that equity cost with after-tax debt cost to set the company's minimum investment hurdle rate.
- **DCF (Discounted Cash Flow) & FCFF:** Estimates what a business is worth today by discounting its future operating cash flows (`FCFF`) back to present value using WACC.
- **Gordon Growth Terminal Value:** Captures the ongoing value of a business beyond Year 5 assuming steady, sustainable long-term growth (`g`, where `WACC > g`).

---

## 5. Verified Quantitative Results

| Modeling Module | Verified Metric | Financial Insight |
|---|---|---|
| **Markowitz GMV Portfolio** | **37.5% Nifty / 62.5% Gold** → **`4.08%` monthly $\sigma$** | Cuts volatility **31.6%** vs. 100% Nifty (`5.97%`) due to low correlation (`r = +0.1825`) |
| **Max Sharpe Portfolio ($R_f = 6.5\%$)** | **46% Nifty / 54% Gold** → **Sharpe `0.388`** | Delivers `12.05%` annualized return at `4.13%` monthly volatility |
| **Case 1: GCP Balanced Capital** | **$K_e = 13.20\%$**, **$K_d = 7.00\%$**, **WACC `11.13%`** | `66.7%` equity / `33.3%` debt ($\beta = 1.2$, `30%` tax shield) |
| **Case 2: High-Beta Growth** | **$K_e = 24.80\%$**, **$K_d = 7.20\%$**, **WACC `20.24%`** | High $\beta = 1.8$ drives a steep equity hurdle rate |
| **Case 3: Leveraged Industrial** | **$K_e = 34.50\%$**, **$K_d = 9.10\%$**, **WACC `19.43%`** | `59.3%` debt share + `30%` tax shield moderates $\beta = 2.5$ equity risk |

---

## 6. Visual Highlights

| 2-Asset Markowitz Efficient Frontier | Diversification Risk Reduction |
|---|---|
| ![Markowitz Efficient Frontier](assets/charts/01_markowitz_efficient_frontier.png) | ![Diversification Risk Reduction](assets/charts/02_diversification_risk_reduction.png) |
| *Traces 0%–100% Nifty/Gold allocations, highlighting GMV and Max Sharpe portfolios.* | *Shows the 31.6% volatility drop achieved by pairing Nifty 50 with Gold.* |

| Corporate Cost of Capital (CAPM & WACC) | 5-Year DCF Valuation Sensitivity |
|---|---|
| ![CAPM WACC Cases](assets/charts/03_capm_wacc_corporate_cases.png) | ![DCF WACC Sensitivity](assets/charts/04_dcf_wacc_sensitivity.png) |
| *Compares Equity Cost ($K_e$), After-Tax Debt ($K_d$), and blended WACC across 3 capital structures.* | *Illustrates how small WACC shifts strongly impact intrinsic equity value per share.* |

---

## 7. Repository Structure & Quick Start

```text
Quant-Finance-Efficient-Frontier-WACC-DCF/
├── assets/charts/                         # 4 verified analytical charts (1280×720 PNG)
│   ├── 01_markowitz_efficient_frontier.png
│   ├── 02_diversification_risk_reduction.png
│   ├── 03_capm_wacc_corporate_cases.png
│   └── 04_dcf_wacc_sensitivity.png
├── docs/
│   └── gemini_notebook_upload_pack.md
├── notebooks/
│   └── quant_finance_modeling_suite.ipynb # Walkthrough Jupyter notebook
├── scripts/
│   └── generate_charts.ps1                # Chart generator
├── src/
│   ├── __init__.py
│   └── quant_finance_engine.py            # Markowitz frontier, CAPM/WACC & DCF engine
├── tests/
│   └── test_quant_finance.py              # Pytest math & privacy checks
├── streamlit_app.py                       # 4-tab Quant Finance & Valuation Terminal
├── requirements.txt
├── .gitattributes
├── .gitignore
└── README.md
```

### Quick Start
```bash
pip install -r requirements.txt
pytest -v tests/
streamlit run streamlit_app.py
```

---

## 8. Role Attribution & Limitations

- **Role:** Individual Project (MBA Financial Analytics).
- **Limitations:** Strictly excludes raw stock CSV dumps and third-party templates; models are built for quantitative-finance demonstration and analytical education and do not constitute personalized investment advice.
