# Quantitative Financial Analytics Suite: Markowitz Efficient Frontier, CAPM/WACC & DCF Valuation

> **Portfolio Risk-Return Optimization (21-Year Nifty 50 + Gold), Corporate Cost of Capital (CAPM/WACC) & 5-Year DCF Valuation Sensitivity Terminal**

[![Live Interactive Terminal](https://img.shields.io/badge/Streamlit-Quant%20Finance%20Terminal-FF4B4B?logo=streamlit&logoColor=white)](https://quant-finance-efficient-frontier-wacc-dcf.streamlit.app)
[![Notebook](https://img.shields.io/badge/Jupyter-Walkthrough%20Notebook-F37626?logo=jupyter&logoColor=white)](notebooks/quant_finance_modeling_suite.ipynb)
[![Tests](https://img.shields.io/badge/Pytest-Unit%20Tested-0A9EDC?logo=pytest&logoColor=white)](tests/test_quant_finance.py)

> **Live Interactive Dashboard:** [`Quantitative Financial Analytics Suite`](https://quant-finance-efficient-frontier-wacc-dcf.streamlit.app)

## Executive Impact & Contribution Highlights

- **Modeled** a 2-asset **Markowitz Efficient Frontier** on 21 years of historical **Nifty 50 (`12.82%` CAGR, `5.97%` monthly $\sigma$)** and **Gold (`11.39%` CAGR, `4.84%` monthly $\sigma$)** returns (`r = +0.1825`), proving that a **37.5% Nifty / 62.5% Gold GMV allocation** slashes monthly volatility by **31.6%** (`5.97% → 4.08%`) while preserving `11.93%` annualized return.
- **Engineered** a reproducible **CAPM Cost of Equity ($K_e$), After-Tax Cost of Debt ($K_d$), and WACC** engine across 3 verified corporate capital-structure cases (`11.13%`, `20.24%`, and `19.43%` WACC) coupled with a **5-year FCFF + Gordon Growth DCF valuation model** and 2D WACC × terminal-growth sensitivity matrix.
- **Consolidated** fragmented MBA Financial Analytics Excel workbooks into a clean Python library, a 4-tab **Streamlit Quant Finance Terminal**, a client-friendly Jupyter notebook ([quant_finance_modeling_suite.ipynb](notebooks/quant_finance_modeling_suite.ipynb)), and automated `pytest` verification.

---

## 1. Verified Quantitative Results

| Modeling Module | Verified Metric | Financial Insight |
|---|---|---|
| **Markowitz GMV Portfolio** | **37.5% Nifty / 62.5% Gold** → **`4.08%` monthly $\sigma$** | Cuts volatility **31.6%** vs. 100% Nifty (`5.97%`) due to low correlation (`r = +0.1825`) |
| **Max Sharpe Portfolio ($R_f = 6.5\%$)** | **46% Nifty / 54% Gold** → **Sharpe `0.388`** | Delivers `12.05%` annualized return at `4.13%` monthly volatility |
| **Case 1: GCP Balanced Capital** | **$K_e = 13.20\%$**, **$K_d = 7.00\%$**, **WACC `11.13%`** | `66.7%` equity / `33.3%` debt ($\beta = 1.2$, `30%` tax shield) |
| **Case 2: High-Beta Growth** | **$K_e = 24.80\%$**, **$K_d = 7.20\%$**, **WACC `20.24%`** | High $\beta = 1.8$ drives steep equity hurdle rate |
| **Case 3: Leveraged Industrial** | **$K_e = 34.50\%$**, **$K_d = 9.10\%$**, **WACC `19.43%`** | `59.3%` debt share + `30%` tax shield moderates $\beta = 2.5$ equity risk |

---

## 2. Visual Highlights

### 2-Asset Markowitz Efficient Frontier (Nifty 50 + Gold)
![Markowitz Efficient Frontier](assets/charts/01_markowitz_efficient_frontier.png)

### Diversification Risk Reduction (Standalone vs. Optimal Blends)
![Diversification Risk Reduction](assets/charts/02_diversification_risk_reduction.png)

### Corporate Cost of Capital (CAPM $K_e$, After-Tax $K_d$ & WACC)
![CAPM WACC Cases](assets/charts/03_capm_wacc_corporate_cases.png)

### 5-Year DCF Valuation Sensitivity Across WACC Rates
![DCF WACC Sensitivity](assets/charts/04_dcf_wacc_sensitivity.png)

---

## 3. Repository Structure

```text
11-quant-finance-efficient-frontier-wacc-dcf/
├── streamlit_app.py                     # 4-tab Quant Finance & Valuation Terminal
├── notebooks/
│   └── quant_finance_modeling_suite.ipynb # Client-friendly walkthrough notebook
├── src/
│   ├── __init__.py
│   └── quant_finance_engine.py          # Markowitz frontier, CAPM/WACC & DCF engine
├── tests/
│   └── test_quant_finance.py            # Automated pytest math & privacy checks
├── scripts/
│   └── generate_charts.ps1              # Publication-grade PNG chart generator
├── assets/charts/                       # 4 verified analytical charts (1280x720 PNG)
├── docs/gemini_notebook_upload_pack.md  # NotebookLM interview prep pack
├── requirements.txt
└── .gitignore
```

---

## 4. Quick Start

```bash
pip install -r requirements.txt
pytest -v tests/
streamlit run streamlit_app.py
```

---

## 5. Role Attribution & Limitations
- **Role:** Individual Project (MBA Financial Analytics).
- **Limitations:** Strictly excludes third-party classmate files, raw stock CSV dumps, and Screener.in templates; models are built for educational and quantitative-analytics demonstration and do not constitute investment advice.
