def score_lead(data: dict) -> dict:
    """Compute a basic lead score from example fields."""
    score = 0
    reasons = []

    company_size = data.get('company_size', 0)
    if company_size >= 500:
        score += 40
        reasons.append('Large company')
    elif company_size >= 50:
        score += 20
        reasons.append('Mid-sized company')
    else:
        score += 5
        reasons.append('Small company')

    interactions = data.get('interactions', 0)
    score += min(interactions * 5, 30)
    reasons.append(f'{interactions} interactions')

    intent = data.get('intent', '').lower()
    if 'buy' in intent or 'purchase' in intent:
        score += 30
        reasons.append('High purchase intent')

    # clamp to 0-100
    score = max(0, min(100, score))

    return {"score": score, "reasons": reasons}
