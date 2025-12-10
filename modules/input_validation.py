def get_valid_score():
    """
    Ensures user enters:
    - A number
    - Non-empty input
    - Value between 0 and 100
    """
    while True:
        user_input = input("Enter student score (0–100): ").strip()

        if user_input == "":
            print("Error: Input cannot be empty.")
            continue
        
        try:
            score = float(user_input)
        except ValueError:
            print("Error: Please enter a numeric value.")
            continue

        if 0 <= score <= 100:
            return score
        else:
            print("Error: Score must be between 0 and 100.")