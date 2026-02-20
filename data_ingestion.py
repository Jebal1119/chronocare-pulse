import random

def generate_health_data():
    data = []

    for day in range(365):
        entry = {
            "day": day,
            "heart_rate": random.randint(60, 100),
            "sleep_hours": round(random.uniform(5, 8), 2),
            "glucose": random.randint(80, 120)
        }

        # Introduce anomalies randomly
        if random.random() < 0.05:
            entry["heart_rate"] = random.randint(110, 150)

        if random.random() < 0.05:
            entry["sleep_hours"] = round(random.uniform(2, 4), 2)

        if random.random() < 0.05:
            entry["glucose"] = random.randint(150, 200)

        data.append(entry)

    return data