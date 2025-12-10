from modules.input_validation import get_valid_score
from modules.grade_calculator import calculate_grade

def main():
    print("\n=== Student Grade Management System ===")
    score = get_valid_score()
    grade = calculate_grade(score)
    print(f"\nFinal Result: Score = {score} → Grade = {grade}")

if __name__ == "__main__":
    main()