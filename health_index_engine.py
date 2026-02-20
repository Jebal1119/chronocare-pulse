def calculate_health_index(memory, drift_report):

    anomaly_count = len(memory["micro_memory"])
    drift_score = drift_report["drift_score"]

    anomaly_weight = anomaly_count * 1.5
    drift_weight = drift_score * 10

    score = 100 - (anomaly_weight + drift_weight)

    if score < 0:
        score = 0

    if score > 100:
        score = 100

    return round(score, 2)