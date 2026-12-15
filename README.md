# OpenFinance Toolkit

An early-stage, dependency-free Python toolkit for learning reproducible financial valuation.

## Getting started

Requires Python 3.10 or later. No API keys or external packages are required.

```bash
python example.py
python -m unittest discover -s tests -v
```

## Current functionality

- FCFF discounted cash flow with a Gordon-growth terminal value.
- Enterprise value, equity value and value per share.
- EV/EBITDA peer-median valuation.
- Example WACC and terminal-growth sensitivity analysis.
- Input validation and unit tests.

The example uses invented financial figures. All monetary values must have consistent units, such as EUR millions, and shares must use the same scale. Rates are decimals (0.09 = 9%). Forecast cash flows are assumed to arrive at year end. Equity value is enterprise value less net debt; real-world valuations may require additional adjustments.

## Roadmap

Possible future additions: financial statement import and normalization, more valuation methods, structured reports, and documentation for finance students. These are not implemented yet.

## Limitations

This is an educational prototype, not investment advice, a validated commercial model, or a claim of existing users. The perpetuity method assumes sustainable positive terminal cash flow and growth below WACC. Peer selection and assumptions require independent judgment.

## Contributing

Issues and pull requests that improve correctness, documentation or examples are welcome. Include tests for changes to calculations.

Licensed under MIT.
