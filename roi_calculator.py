#!/usr/bin/env python3
"""Minimal CLI to compare Cloud LLM API costs vs. local AI hardware ROI."""

import argparse


def calculate_roi(
    daily_requests: int,
    in_tokens: int,
    out_tokens: int,
    in_rate_per_1m: float,
    out_rate_per_1m: float,
    hardware_cost: float,
    monthly_power_cost: float,
    days_per_month: int = 30,
) -> dict:
    monthly_requests = daily_requests * days_per_month
    monthly_in_tokens = monthly_requests * in_tokens
    monthly_out_tokens = monthly_requests * out_tokens

    monthly_api_cost = (
        (monthly_in_tokens / 1_000_000) * in_rate_per_1m
        + (monthly_out_tokens / 1_000_000) * out_rate_per_1m
    )
    net_monthly_savings = monthly_api_cost - monthly_power_cost
    break_even_months = (
        hardware_cost / net_monthly_savings if net_monthly_savings > 0 else None
    )

    return {
        "monthly_api_cost": monthly_api_cost,
        "monthly_power_cost": monthly_power_cost,
        "net_monthly_savings": net_monthly_savings,
        "break_even_months": break_even_months,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Compare Cloud LLM API spend vs. local AI hardware ROI."
    )
    parser.add_argument("--daily-requests", type=int, default=500)
    parser.add_argument("--in-tokens", type=int, default=1000)
    parser.add_argument("--out-tokens", type=int, default=500)
    parser.add_argument("--in-rate", type=float, default=2.50, help="USD per 1M input tokens")
    parser.add_argument("--out-rate", type=float, default=10.00, help="USD per 1M output tokens")
    parser.add_argument("--hardware-cost", type=float, default=1500.0, help="Upfront hardware cost (USD)")
    parser.add_argument("--monthly-power", type=float, default=20.0, help="Monthly electricity cost (USD)")
    args = parser.parse_args()

    res = calculate_roi(
        daily_requests=args.daily_requests,
        in_tokens=args.in_tokens,
        out_tokens=args.out_tokens,
        in_rate_per_1m=args.in_rate,
        out_rate_per_1m=args.out_rate,
        hardware_cost=args.hardware_cost,
        monthly_power_cost=args.monthly_power,
    )

    print(f"Monthly Cloud API Cost : ${res['monthly_api_cost']:.2f}")
    print(f"Monthly Local Power    : ${res['monthly_power_cost']:.2f}")
    print(f"Net Monthly Savings    : ${res['net_monthly_savings']:.2f}")
    if res["break_even_months"] is not None:
        print(f"Estimated Break-Even   : {res['break_even_months']:.1f} months")
    else:
        print("Estimated Break-Even   : Not reached at current volume")


if __name__ == "__main__":
    main()
