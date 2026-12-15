"""Simple valuation methods. Use consistent currency units for all inputs."""

from dataclasses import dataclass
from math import isfinite
from statistics import median
from typing import Iterable


@dataclass(frozen=True)
class DCFResult:
    present_value_cash_flows: float
    present_value_terminal: float
    enterprise_value: float
    equity_value: float
    value_per_share: float


def _finite(value: float, name: str) -> float:
    value = float(value)
    if not isfinite(value):
        raise ValueError(f"{name} must be finite")
    return value


def discounted_cash_flow(
    cash_flows: Iterable[float],
    wacc: float,
    terminal_growth: float,
    net_debt: float,
    shares: float,
) -> DCFResult:
    """Value end-of-year FCFF using the Gordon growth method.

    Rates are decimals (0.08 = 8%). Net debt can be negative.
    Shares must use the same scale as cash flows (e.g. millions).
    """
    flows = tuple(_finite(x, "Cash flow") for x in cash_flows)
    wacc = _finite(wacc, "WACC")
    growth = _finite(terminal_growth, "Terminal growth")
    debt = _finite(net_debt, "Net debt")
    shares = _finite(shares, "Shares")
    if not flows or shares <= 0:
        raise ValueError("Provide at least one cash flow and positive shares")
    if not -1 < growth < wacc:
        raise ValueError("Terminal growth must exceed -100% and be below WACC")
    if flows[-1] <= 0:
        raise ValueError("Final-year FCFF must be positive for this terminal model")
    pv = sum(cf / (1 + wacc) ** t for t, cf in enumerate(flows, start=1))
    terminal = flows[-1] * (1 + growth) / (wacc - growth)
    pv_terminal = terminal / (1 + wacc) ** len(flows)
    ev = pv + pv_terminal
    equity = ev - debt
    return DCFResult(pv, pv_terminal, ev, equity, equity / shares)


def comparable_valuation(
    target_ebitda: float, peer_ev_ebitda: Iterable[float], net_debt: float
) -> tuple[float, float, float]:
    """Return median peer EV/EBITDA, implied enterprise value, and equity value."""
    ebitda = _finite(target_ebitda, "EBITDA")
    multiples = tuple(_finite(x, "Multiple") for x in peer_ev_ebitda)
    debt = _finite(net_debt, "Net debt")
    if ebitda <= 0 or not multiples or any(x <= 0 for x in multiples):
        raise ValueError("Positive EBITDA and peer multiples are required")
    multiple = median(multiples)
    ev = ebitda * multiple
    return multiple, ev, ev - debt
