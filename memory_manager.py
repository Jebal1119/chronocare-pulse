def create_dual_memory(compressed, anomalies):
    return {
        "macro_memory": compressed,
        "micro_memory": anomalies
    }