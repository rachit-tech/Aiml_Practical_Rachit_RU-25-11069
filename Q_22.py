def practical_22():
    """Small illustrative Bayesian weather classifier."""
    # Illustrative priors and likelihoods; not trained weather data.
    priors = {"Rainy": 0.30, "Sunny": 0.40, "Cloudy": 0.30}
    print("Enter observations:")
    humidity = float(input("Humidity percentage (0-100): "))
    temperature = float(input("Temperature in Celsius: "))

    if not 0 <= humidity <= 100:
        print("Humidity must be between 0 and 100.")
        return

    # Likelihoods are illustrative conditional scores for demonstration.
    if humidity >= 75:
        humidity_likelihood = {"Rainy": 0.8, "Sunny": 0.1, "Cloudy": 0.6}
    elif humidity <= 40:
        humidity_likelihood = {"Rainy": 0.1, "Sunny": 0.8, "Cloudy": 0.2}
    else:
        humidity_likelihood = {"Rainy": 0.4, "Sunny": 0.4, "Cloudy": 0.7}

    if temperature >= 30:
        temp_likelihood = {"Rainy": 0.2, "Sunny": 0.8, "Cloudy": 0.4}
    elif temperature <= 20:
        temp_likelihood = {"Rainy": 0.7, "Sunny": 0.3, "Cloudy": 0.6}
    else:
        temp_likelihood = {"Rainy": 0.5, "Sunny": 0.6, "Cloudy": 0.7}

    scores = {
        weather: priors[weather] * humidity_likelihood[weather] * temp_likelihood[weather]
        for weather in priors
    }
    total = sum(scores.values())
    posterior = {w: score / total for w, score in scores.items()}
    prediction = max(posterior, key=posterior.get)

    print("Posterior probabilities:")
    for weather, probability in posterior.items():
        print(f"{weather}: {probability:.3f}")
    print("Predicted weather:", prediction)
    print("Note: likelihood values are illustrative, not a real forecast model.")
practical_22()