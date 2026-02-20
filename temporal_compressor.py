def compress_temporal_data(data):
    compressed = []

    for i in range(0, len(data), 7):
        week = data[i:i+7]

        avg_hr = sum(d["heart_rate"] for d in week) / len(week)
        avg_sleep = sum(d["sleep_hours"] for d in week) / len(week)
        avg_glucose = sum(d["glucose"] for d in week) / len(week)

        compressed.append({
            "week": i // 7,
            "avg_heart_rate": round(avg_hr, 2),
            "avg_sleep": round(avg_sleep, 2),
            "avg_glucose": round(avg_glucose, 2)
        })

    return compressed