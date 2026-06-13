def calculate_safety_score(violations):
    """
    Advanced Safety Score Calculation Algorithm
    
    Formula:
    - Base Score: 100
    - Violation Severity Weight: Critical (40%), Major (25%), Minor (15%)
    - Frequency Multiplier: Each repeated violation increases penalty
    - Risk Factor: Cumulative impact on driving behavior
    - Final Score: (Base × Severity) × Frequency × Risk = Final Score
    """
    
    # Violation Classification by Severity
    critical_violations = {
        "Drunk Driving": 45,
        "Overspeeding": 30
    }
    
    major_violations = {
        "No Helmet": 20,
        "Mobile While Driving": 25,
        "No Seatbelt": 18
    }
    
    # Calculate violation count
    violation_count = len(violations)
    
    # Initialize score
    base_score = 100
    total_penalty = 0
    
    # Calculate penalties based on violation type
    for violation in violations:
        if violation in critical_violations:
            total_penalty += critical_violations[violation]
        elif violation in major_violations:
            total_penalty += major_violations[violation]
        else:
            total_penalty += 10
    
    # Frequency multiplier (penalize multiple violations more)
    frequency_multiplier = 1 + (violation_count * 0.15)
    
    # Risk factor based on violation severity
    high_risk_count = sum(1 for v in violations if v in critical_violations)
    risk_factor = 1 + (high_risk_count * 0.25)
    
    # Calculate final penalty
    final_penalty = total_penalty * frequency_multiplier * risk_factor
    
    # Calculate final score
    score = base_score - final_penalty
    score = max(0, min(100, score))  # Ensure score is between 0-100
    
    # Advanced Level Classification
    if score >= 85:
        level = "🟢 Excellent Driver - Safe Practices"
    elif score >= 70:
        level = "🟢 Good Driver - Minor Caution Areas"
    elif score >= 55:
        level = "🟡 Average Driver - Moderate Risk"
    elif score >= 40:
        level = "🟠 Risky Driver - High Caution Needed"
    else:
        level = "🔴 Critical Risk - Immediate Action Required"
    
    return int(score), level