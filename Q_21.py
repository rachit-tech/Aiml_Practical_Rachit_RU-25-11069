def practical_21():
    """Combine independent rule confidence factors using a simple CF model."""
    rules = {"fever": 0.8, "cough": 0.7, "headache": 0.6}
    symptoms = {
        s.strip().lower()
        for s in input("Enter symptoms separated by commas: ").split(",")
    }
    matched = [rules[s] for s in symptoms if s in rules]

    # For positive confidence factors: CFcombine = CF1 + CF2*(1-CF1)
    confidence = 0.0
    for cf in matched:
        confidence = confidence + cf * (1 - confidence)

    print("Matched symptoms:", [s for s in symptoms if s in rules])
    print(f"Combined confidence factor: {confidence:.4f}")
    print(f"Confidence percentage: {confidence * 100:.2f}%")

practical_21()