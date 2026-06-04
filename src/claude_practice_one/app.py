def calculate_total(price: float, tax_rate: float) -> float:
    """Calculates the total price including tax."""
    if price < 0 or tax_rate < 0:
        raise ValueError("Price and tax rate must be positive numbers.")
    return round(price + (price * tax_rate), 2)


if __name__ == "__main__":
    # Quick manual test
    print(f"Total for $100 with 5% tax: ${calculate_total(100, 0.05)}")
