def creditCategory(score):
    if score < 580:
        return "Poor"
    elif score >= 580 and score < 670:
        return "Fair"
    elif score >= 670 and score < 740:
        return "Good"
    elif score >= 740 and score < 800:
        return "Very Good"
    else:
        return "Excellent"

answer = creditCategory(570)
print(answer)