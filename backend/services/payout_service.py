def calculate_payout(weekly_income, trigger_count):

    daily_income = weekly_income / 7

    # Add severity multiplier
    severity_factor = 1 + (0.2 * trigger_count)

    payout = daily_income * trigger_count * severity_factor

    return int(min(payout, weekly_income))