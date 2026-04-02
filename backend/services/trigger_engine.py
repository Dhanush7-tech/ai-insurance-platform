import random


def get_environment_data():
    return {
        "temperature": random.randint(25, 45),
        "rainfall": random.randint(0, 50),
        "aqi": random.randint(50, 400)
    }


def check_trigger():
    data = get_environment_data()

    triggers = []

    # realistic thresholds
    if data["rainfall"] > 10:
        triggers.append("Heavy Rain")

    if data["temperature"] > 38:
        triggers.append("Extreme Heat")

    if data["aqi"] > 300:
        triggers.append("Severe Pollution")

    return triggers, data