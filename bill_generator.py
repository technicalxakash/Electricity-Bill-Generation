def calculate_monthly_bill(units_kwh, tariff=6, power_factor=1.0):
    amount = units_kwh * tariff

    # Power factor penalty
    if power_factor < 0.9:
        amount += amount * 0.05  # 5%

    return round(amount, 2)
