from fastapi import APIRouter
from database.db import get_db_connection
from services.risk_model import calculate_risk, calculate_premium
from schemas.user_schema import User

router = APIRouter()

@router.post("/register")
def register_user(user: User):

    risk = calculate_risk(user.location, user.weekly_income)
    premium = calculate_premium(risk, user.weekly_income)

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO users (name, phone, platform, location, weekly_income)
    VALUES (?, ?, ?, ?, ?)
    """, (
        user.name,
        user.phone,
        user.platform,
        user.location,
        user.weekly_income
    ))

    conn.commit()
    conn.close()

    return {
        "message": "User registered successfully ✅",
        "risk_score": risk,
        "weekly_premium": premium
    }