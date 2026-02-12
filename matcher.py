from rapidfuzz import process, fuzz


def confidence_label(score):
    if score >= 90:
        return "Very High"
    elif score >= 75:
        return "High"
    elif score >= 60:
        return "Medium"
    else:
        return "Low"


def get_best_match_with_threshold(input_name, names_list, threshold=60):
    """
    Returns best match only if similarity is above threshold
    """

    match = process.extractOne(
        input_name,
        names_list,
        scorer=fuzz.WRatio
    )

    if match is None:
        return {
            "input": input_name,
            "best_match": None,
            "score": 0,
            "confidence": "None",
            "message": "No match found"
        }

    name, score, _ = match

    if score < threshold:
        return {
            "input": input_name,
            "best_match": None,
            "score": round(score, 2),
            "confidence": confidence_label(score),
            "message": "No reliable match found"
        }

    return {
        "input": input_name,
        "best_match": name,
        "score": round(score, 2),
        "confidence": confidence_label(score),
        "message": "Match found"
    }


def get_ranked_matches(input_name, names_list, limit=5):
    """
    Returns ranked matches list
    """

    matches = process.extract(
        input_name,
        names_list,
        scorer=fuzz.WRatio,
        limit=limit
    )

    ranked_list = []

    for m in matches:
        ranked_list.append({
            "name": m[0],
            "score": round(m[1], 2),
            "confidence": confidence_label(m[1])
        })

    return ranked_list
