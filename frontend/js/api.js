const BASE_URL = "http://127.0.0.1:8000";

async function register() {

    const data = {
        name: document.getElementById("name").value,
        phone: document.getElementById("phone").value,
        platform: document.getElementById("platform").value,
        location: document.getElementById("location").value,
        weekly_income: parseInt(document.getElementById("income").value)
    };

    const res = await fetch(`${BASE_URL}/register`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    });

    const result = await res.json();

    document.getElementById("result").innerText =
        `Risk: ${result.risk_score}, Premium: ₹${result.weekly_premium}`;
}