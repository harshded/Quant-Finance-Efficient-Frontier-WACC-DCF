"""Unit tests & privacy guards for Project #11 (Quant Finance Suite)."""

from __future__ import annotations

import pathlib
import pytest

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

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_markowitz_gmv_strictly_beats_standalone_risk() -> None:
    opt = find_gmv_and_max_sharpe(NIFTY_GOLD_PARAMS_21YR)
    gmv = opt["gmv_portfolio"]
    nifty = opt["nifty_only"]
    gold = opt["gold_only"]

    assert gmv["monthly_risk_pct"] < nifty["monthly_risk_pct"]
    assert gmv["monthly_risk_pct"] < gold["monthly_risk_pct"]
    assert gmv["monthly_risk_pct"] == pytest.approx(4.08, abs=0.05)
    assert opt["max_sharpe_portfolio"]["sharpe_ratio"] >= gmv["sharpe_ratio"]
    assert len(compute_efficient_frontier(steps=21)) == 21

    with pytest.raises(ValueError):
        compute_portfolio_metrics(1.2)


def test_capm_wacc_matches_verified_excel_cases() -> None:
    c1 = compute_capm_wacc(**{k: v for k, v in WACC_CASES_VERIFIED[0].items() if k != "case_id"})
    assert c1["cost_of_equity_pct"] == pytest.approx(13.20, abs=0.02)
    assert c1["after_tax_cost_of_debt_pct"] == pytest.approx(7.00, abs=0.02)
    assert c1["wacc_pct"] == pytest.approx(11.13, abs=0.02)

    c2 = compute_capm_wacc(**{k: v for k, v in WACC_CASES_VERIFIED[1].items() if k != "case_id"})
    assert c2["cost_of_equity_pct"] == pytest.approx(24.80, abs=0.02)
    assert c2["wacc_pct"] == pytest.approx(20.24, abs=0.02)


def test_dcf_valuation_monotonicity_and_guardrails() -> None:
    low_wacc = compute_dcf_valuation(wacc=0.10, terminal_growth=0.045)
    high_wacc = compute_dcf_valuation(wacc=0.13, terminal_growth=0.045)
    assert low_wacc["intrinsic_value_per_share_inr"] > high_wacc["intrinsic_value_per_share_inr"]
    assert len(compute_dcf_sensitivity_grid()) == 5

    with pytest.raises(ValueError):
        compute_dcf_valuation(wacc=0.04, terminal_growth=0.05)


def test_sanitization_no_third_party_student_or_raw_files() -> None:
    assert list(REPO_ROOT.rglob("*.csv")) == []
    assert [p for p in REPO_ROOT.rglob("*.xlsx") if "excel_models" not in p.parts] == []
    forbidden = ["1062241595", "Nishad", "Fulpagare", "1062242102", "C:\\Users\\"]
    for p in REPO_ROOT.rglob("*"):
        if p.is_file() and p.suffix in {".py", ".md", ".ipynb"} and p.name != "test_quant_finance.py":
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for tok in forbidden:
                assert tok not in txt, f"Forbidden token '{tok}' found in {p}"
