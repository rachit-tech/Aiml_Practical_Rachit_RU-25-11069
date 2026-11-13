
def practical_19():
    """Calculate posterior probability using Bayes' theorem."""
    prevalence = float(input("P(Disease), e.g. 0.01: "))
    sensitivity = float(input("P(Positive | Disease), e.g. 0.95: "))
    false_positive = float(input("P(Positive | No Disease), e.g. 0.05: "))

    if not all(0 <= x <= 1 for x in (prevalence, sensitivity, false_positive)):
        print("All probabilities must be between 0 and 1.")
        return

    p_positive = sensitivity * prevalence + false_positive * (1 - prevalence)
    if p_positive == 0:
        print("P(Positive) is zero; posterior is undefined.")
        return

    posterior = sensitivity * prevalence / p_positive
    print(f"P(Positive) = {p_positive:.4f}")
    print(f"P(Disease | Positive) = {posterior:.4f}")
    print(f"Posterior probability = {posterior * 100:.2f}%")
practical_19()