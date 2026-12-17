def detect_rater_drift(rater_scores: list[float], gold_scores: list[float], max_mae: float = 0.5) -> dict:
    mae = round(sum(abs(r - g) for r, g in zip(rater_scores, gold_scores)) / max(1, len(gold_scores)), 4)
    return {'mae': mae, 'drifted': mae > max_mae}
