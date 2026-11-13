def practical_17():
    """Simple age-based eligibility demonstration; verify local legal rules."""
    age = int(input("Enter age in completed years: "))
    print("\nEligibility (age criteria only):")
    print("Voting in India:", "Eligible" if age >= 18 else "Not eligible")
    print("Private motor vehicle driving licence:", "Age criterion met" if age >= 18 else "Not eligible by age")
    print("Employment example (18+ policy):", "Age criterion met" if age >= 18 else "Not eligible under this example rule")
    print("Note: Actual eligibility may depend on registration, licence class, job and other legal requirements.")
practical_17()