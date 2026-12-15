"""Run a synthetic worked example: python example.py."""
from openfinance import comparable_valuation, discounted_cash_flow

flows = [12, 14, 16, 18, 20]
net_debt = 25
shares = 10
result = discounted_cash_flow(flows, 0.09, 0.02, net_debt, shares)
print(f"DCF enterprise value: EUR {result.enterprise_value:.2f}m")
print(f"DCF equity value: EUR {result.equity_value:.2f}m")
print(f"DCF value per share: EUR {result.value_per_share:.2f}")
multiple, ev, equity = comparable_valuation(17, [8, 10, 12, 9], net_debt)
print(f"Median EV/EBITDA: {multiple:.1f}x; implied EV: EUR {ev:.2f}m")
print(f"Implied equity value: EUR {equity:.2f}m")
print("\nDCF sensitivity (EUR per share)")
for wacc in [0.08, 0.09, 0.10]:
    values = [discounted_cash_flow(flows, wacc, g, net_debt, shares).value_per_share
              for g in [0.01, 0.02, 0.03]]
    print(f"WACC {wacc:.0%}: " + " | ".join(f"{v:.2f}" for v in values))
