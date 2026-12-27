"""Validation helpers for Streamlit bill calculations."""

import math


def amount_to_paisa(amount):
    """Convert a PKR amount to integer paisa without float overflow."""
    try:
        amount = float(amount)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError("Bill amount must be a valid number.") from exc

    if not math.isfinite(amount) or amount < 0:
        raise ValueError("Bill amount must be a non-negative finite number.")

    paisa_value = amount * 100
    if not math.isfinite(paisa_value):
        raise ValueError("Bill amount is too large to convert to paisa safely.")

    return int(round(paisa_value))
