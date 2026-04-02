import random

# Simple risk calculation (can upgrade later with ML)
def calculate_risk(location, income):
    
    # Example logic (you can improve later)
    risk = 0.5

    # High-risk conditions (mock logic)
    if location.lower() in ["chennai", "mumbai"]:
        risk += 0.3   # coastal → rain risk

    if income > 8000:
        risk += 0.2   # higher income → higher exposure

    return min(risk, 1.0)


def calculate_premium(risk, income):
    
    base_price = 50  # weekly base

    # premium formula
    premium = base_price + (risk * income * 0.01)

    return int(premium)