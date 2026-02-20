def calculate_health_drift(compressed_data):

    half = len(compressed_data) // 2
    first_half = compressed_data[:half]
    second_half = compressed_data[half:]

    def avg(data, key):
        return sum(d[key] for d in data) / len(data)

    drift_report = {}

    hr_drift = avg(second_half, "avg_heart_rate") - avg(first_half, "avg_heart_rate")
    sleep_drift = avg(second_half, "avg_sleep") - avg(first_half, "avg_sleep")
    glucose_drift = avg(second_half, "avg_glucose") - avg(first_half, "avg_glucose")

    drift_score = 0

    if hr_drift > 5:
        drift_score += 1
    if sleep_drift < -1:
        drift_score += 1
    if glucose_drift > 10:
        drift_score += 1

    drift_report["heart_rate_shift"] = round(hr_drift, 2)
    drift_report["sleep_shift"] = round(sleep_drift, 2)
    drift_report["glucose_shift"] = round(glucose_drift, 2)
    drift_report["drift_score"] = drift_score

    return drift_report