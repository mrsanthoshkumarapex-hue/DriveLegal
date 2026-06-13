def predict_risk(score):

    if score >= 80:
        return "Low Accident Risk"

    elif score >= 50:
        return "Medium Accident Risk"

    return "High Accident Risk"