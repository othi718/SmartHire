def calculate_match(candidate_skills, required_skills):
    candidate_set = set(s.lower() for s in candidate_skills)
    required_set  = set(s.lower() for s in required_skills)

    if not required_set:
        return {'score': 0, 'matched': [], 'missing': []}

    matched = candidate_set & required_set
    missing = required_set - candidate_set
    score   = round(len(matched) / len(required_set) * 100, 1)

    return {
        'score':   score,
        'matched': list(matched),
        'missing': list(missing),
    }