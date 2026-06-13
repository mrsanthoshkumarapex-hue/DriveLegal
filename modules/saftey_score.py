def calculate_safety_score(violations):

    score = 100

    penalties = {
        "No Helmet": 20,
        "No Seatbelt": 15,
        "Overspeeding": 25,
        "Mobile While Driving": 20,
        "Drunk Driving": 40
    }

    for violation in violations:
        score -= penalties.get(violation, 0)

    score = max(score, 0)

    if score >= 80:
        level = "Safe Driver"

    elif score >= 50:
        level = "Moderate Risk"

    else:
        level = "High Risk"

    return score, level