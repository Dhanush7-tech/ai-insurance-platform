from datetime import datetime, timedelta

# In-memory storage (simple for now)
user_claim_history = {}

def check_fraud(user_id):
    
    now = datetime.now()

    if user_id not in user_claim_history:
        user_claim_history[user_id] = []
        return False  # no fraud

    claims = user_claim_history[user_id]

    # Keep only last 7 days
    claims = [c for c in claims if now - c < timedelta(days=7)]
    user_claim_history[user_id] = claims

    # Rule 1: Too many claims in short time
    if len(claims) > 3:
        return True

    return False


def record_claim(user_id):
    now = datetime.now()

    if user_id not in user_claim_history:
        user_claim_history[user_id] = []

    user_claim_history[user_id].append(now)