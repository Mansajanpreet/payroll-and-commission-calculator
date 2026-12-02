# Payroll and Commission Calculator

A beginner-friendly Python project that combines three introductory programming exercises into a menu-driven command-line application.

## Features

- Calculate **gross pay** from hours worked and hourly pay rate.
- Calculate a sales commission and optionally repeat the calculation.
- Calculate commissions for a chosen number of salespeople.
- Report calculated amounts to two decimal places.

## Getting started

Requires Python 3; no external dependencies.

```bash
python main.py
```

You can also run the individual scripts: `python gross_pay.py`, `python commission.py`, or `python count_commission.py`.

## Example calculations

- 40 hours × $15/hour = **$600.00 gross pay**.
- $1,000 in sales × 10% commission = **$100.00 commission**.

All commission rates are entered as **percentages** (enter `10` for 10%, not `0.10`). The original exercises used different commission-rate formats; they were made consistent in this combined version.

## Skills demonstrated

Python functions, input/output, numeric calculations, loops, formatted output, and basic error handling.

## Limitations

This is an educational example, **not a production payroll system**. It does not calculate taxes, overtime, benefits, or deductions. It assumes sensible input values and uses basic floating-point calculations rather than money-specific decimal arithmetic. Currency symbols shown are illustrative.

## Attribution

Based on introductory Python coursework exercises. The original standalone examples were reorganized into functions with a menu and clearer prompts with AI assistance.
