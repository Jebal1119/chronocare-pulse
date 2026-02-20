def detect_anomalies(data):
    anomalies = []

    for entry in data:
        if (
            entry["heart_rate"] > 110 or
            entry["sleep_hours"] < 4 or
            entry["glucose"] > 140
        ):
            anomalies.append(entry)

    return anomalies