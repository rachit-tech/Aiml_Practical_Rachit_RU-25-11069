
def practical_18():
    """IF-THEN production rules for basic car fault diagnosis."""
    print("Answer each question with yes or no.")
    battery = input("Do dashboard lights fail to turn on? ").strip().lower()
    clicking = input("Do you hear a rapid clicking sound when starting? ").strip().lower()
    fuel = input("Is the fuel tank empty or nearly empty? ").strip().lower()
    crank = input("Does the engine crank but fail to start? ").strip().lower()

    if battery == "yes" or clicking == "yes":
        diagnosis = "Possible weak battery or loose/corroded battery connections."
    elif fuel == "yes":
        diagnosis = "Possible empty fuel tank."
    elif crank == "yes":
        diagnosis = "Possible ignition, fuel-delivery or engine-management problem."
    else:
        diagnosis = "No rule matched. Further mechanical inspection is required."
    print("Diagnosis:", diagnosis)

practical_18()