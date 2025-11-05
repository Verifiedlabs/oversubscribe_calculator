#!/usr/bin/env python3
"""oversubscribe.py
Simple Oversubscribe / Allocation calculator for token sales / IDOs.
Calculates pro-rata allocation, allocation percentage, and expected ROI scenarios.
Usage examples:
  python3 oversubscribe.py --total-committed 34000000 --hardcap 2000000 --user-commit 5000
  python3 oversubscribe.py --total-committed 34000000 --hardcap 2000000 --user-commit 5000 --price 0.02 --listing-price 0.10
"""
import argparse
from decimal import Decimal, getcontext

getcontext().prec = 28

def parse_args():
    p = argparse.ArgumentParser(description='Oversubscribe & allocation calculator (pro-rata)')
    p.add_argument('--total-committed', '-t', required=True, type=Decimal,
                   help='Total funds committed to the sale (same unit as user-commit, e.g. USD)')
    p.add_argument('--hardcap', '-h', required=True, type=Decimal,
                   help='Hardcap or target amount (same unit as total-committed)')
    p.add_argument('--user-commit', '-u', required=True, type=Decimal,
                   help='Your committed amount (in same unit, e.g. USD)')
    p.add_argument('--price', '-p', type=Decimal, default=None,
                   help='Token price during sale (optional, e.g. price per token in USD)')
    p.add_argument('--listing-price', '-l', type=Decimal, default=None,
                   help='Estimated listing price for ROI calc (optional)')
    p.add_argument('--decimals', '-d', type=int, default=18,
                   help='Token decimals (affects token quantity display when price is provided)')
    p.add_argument('--units', '-U', default='USD', help='Display currency/units (default USD)')
    return p.parse_args()

def safe_div(a, b):
    try:
        return a / b if b != 0 else None
    except Exception:
        return None

def format_decimal(d):
    if d is None:
        return 'N/A'
    s = format(d, 'f').rstrip('0').rstrip('.') if isinstance(d, (int, float, Decimal)) else str(d)
    return s if s != '' else '0'

def main():
    args = parse_args()
    T = args.total_committed
    H = args.hardcap
    U = args.user_commit
    unit = args.units

    oversub_ratio = safe_div(T, H)
    oversub_percent = (oversub_ratio - 1) * Decimal(100) if oversub_ratio is not None else None

    user_alloc = safe_div(U * H, T) if T and T != 0 else Decimal(0)

    allocation_share = safe_div(user_alloc, H) * Decimal(100) if H and H != 0 else None

    print('\n=== Oversubscribe / Allocation Calculator ===\n')
    print(f'Total committed : {format_decimal(T)} {unit}')
    print(f'Hardcap         : {format_decimal(H)} {unit}')
    print(f'Your commit     : {format_decimal(U)} {unit}\n')

    if oversub_ratio is None:
        print('Oversubscribe   : N/A (division by zero)')
    else:
        print(f'Oversubscribe   : {format_decimal(oversub_ratio)}x  (={format_decimal(oversub_percent)}% over subscribed)')

    print(f'Pro-rata alloc  : {format_decimal(user_alloc)} {unit} (share: {format_decimal(allocation_share)}% of hardcap)')

    if args.price is not None:
        price = args.price
        tokens = safe_div(user_alloc, price) if price and price != 0 else None
        print(f'Price during sale: {format_decimal(price)} {unit} per token')
        print(f'Estimated tokens : {format_decimal(tokens)} tokens')
        if args.listing_price is not None and tokens is not None:
            listing_value = tokens * args.listing_price
            profit = listing_value - user_alloc
            roi = safe_div(profit, user_alloc) * Decimal(100) if user_alloc and user_alloc != 0 else None
            print(f'Listing price    : {format_decimal(args.listing_price)} {unit} per token')
            print(f'Listing value    : {format_decimal(listing_value)} {unit}')
            print(f'Profit (est)     : {format_decimal(profit)} {unit}')
            print(f'ROI (est)        : {format_decimal(roi)}%')
    print('\nNotes: pro-rata allocation assumes equal weighting across contributors and no priority tiers.\n')

if __name__ == '__main__':
    main()
