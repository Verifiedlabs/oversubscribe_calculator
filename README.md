<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=22&pause=1000&color=00D1B2&center=true&vCenter=true&width=780&lines=Verified+Labs+Oversubscribe+Calculator;Pro-rata+IDO+%2F+Launchpad+Allocation;Hitung+commit+vs+hardcap+otomatis" alt="Verified Labs Oversubscribe Calculator" />
</p>



# Oversubscribe Calculator — Verified Labs

Lightweight CLI tool to calculate oversubscribe ratio and your pro-rata allocation for token sales / IDOs.

## Features
- Compute oversubscribe ratio (x) and percent
- Compute pro-rata allocation given total committed, hardcap, and your commit
- Optional token/tokens quantity and listing ROI estimation

## Installation
This tool uses only Python stdlib (Decimal) and works with Python >= 3.8.

```bash
git clone https://github.com/verifiedlabs/oversubscribe_calculator.git
cd oversubscribe_calculator
```

## Usage
```bash
python3 oversubscribe.py --total-committed 34000000 --hardcap 2000000 --user-commit 5000
```

With price + listing price (ROI estimate):
```bash
python3 oversubscribe.py --total-committed 34000000 --hardcap 2000000 --user-commit 5000 --price 0.02 --listing-price 0.1
```

Example output:
```
=== Oversubscribe / Allocation Calculator ===

Total committed : 34000000 USD
Hardcap         : 2000000 USD
Your commit     : 5000 USD

Oversubscribe   : 17x  (=1600% over subscribed)
Pro-rata alloc  : 294.1176470588235294117647059 USD (share: 0.0147058823529411764705882353% of hardcap)
Price during sale: 0.02 USD per token
Estimated tokens : 14705.88235294117647058823529412 tokens
Listing price    : 0.1 USD per token
Listing value    : 1470.58823529411764705882352941 USD
Profit (est)     : 1170.58823529411764705882352941 USD
ROI (est)        : 234.11764705882352941176470588235%
```

## Notes
- Pro-rata allocation assumes one-tier equal-weighted distribution.
- For tiered/priority allocations or guaranteed allocations, the formula differs.
- Results use Decimal for precision; adjust decimals/formatting as needed.

## License
MIT — Verified Labs
