from fastapi import APIRouter
from database.db import get_db_connection
from services.trigger_engine import check_trigger
from services.payout_service import calculate_payout
from services.fraud_detection import check_fraud, record_claim

router = APIRouter()

@router.get("/check-payout")
def check_payout():

    # Step 1: Get environmental data + triggers
    triggers, data = check_trigger()

    # Step 2: Fetch users
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    results = []

    # Step 3: Process each user
    for user in users:

        # If no triggers → no payout
        if not triggers:
            results.append({
                "name": user["name"],
                "status": "No disruption ❌",
                "payout": 0
            })
            continue

        # Step 4: Fraud check
        if check_fraud(user["id"]):
            results.append({
                "name": user["name"],
                "status": "Fraud Suspected ❌",
                "payout": 0
            })
            continue

        # Step 5: Calculate payout
        payout = calculate_payout(user["weekly_income"], len(triggers))

        # Step 6: Record claim
        record_claim(user["id"])

        # Step 7: Append result
        results.append({
            "name": user["name"],
            "triggers": triggers,
            "payout": payout,
            "status": "Approved ✅"
        })

    conn.close()

    return {
        "environment_data": data,
        "trigger_events": triggers,
        "total_users": len(users),
        "results": results
    }
