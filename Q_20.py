def practical_20():
    """Burglary-Alarm Bayesian Network: compute joint and posterior probabilities."""
    # CPT values
    p_b = 0.001
    p_e = 0.002
    p_a_given_be = 0.95
    p_a_given_b_not_e = 0.94
    p_a_given_not_b_e = 0.29
    p_a_given_not_b_not_e = 0.001
    p_j_given_a = 0.90
    p_m_given_a = 0.70

    # Joint P(B, E, A, J, M)
    joint = p_b * p_e * p_a_given_be * p_j_given_a * p_m_given_a
    print(f"P(B, E, A, J, M) = {joint:.8f}")

    # P(J, M | B) = sum over E and A.
    p_alarm_given_b = (
        p_e * p_a_given_be
        + (1 - p_e) * p_a_given_b_not_e
    )
    p_jm_given_b = p_alarm_given_b * p_j_given_a * p_m_given_a
    print(f"P(J, M | B) = {p_jm_given_b:.6f}")

    # Posterior P(B | J, M), summing over earthquake and alarm.
    p_alarm_given_not_b = (
        p_e * p_a_given_not_b_e
        + (1 - p_e) * p_a_given_not_b_not_e
    )
    p_jm_given_not_b = p_alarm_given_not_b * p_j_given_a * p_m_given_a
    numerator = p_jm_given_b * p_b
    denominator = numerator + p_jm_given_not_b * (1 - p_b)
    print(f"P(B | J, M) = {numerator / denominator:.6f}")
practical_20()