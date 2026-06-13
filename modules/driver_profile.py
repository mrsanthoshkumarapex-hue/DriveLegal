def driver_category(score):

    if score >= 90:
        return "Excellent Driver 🏆"

    elif score >= 70:
        return "Good Driver 👍"

    elif score >= 50:
        return "Risk Driver ⚠️"

    return "Danger Driver 🚨"