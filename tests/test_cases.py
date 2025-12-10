from modules.grade_calculator import calculate_grade

print("\n--- Running Test Cases ---")

# TEST CASE 1
print("Test 1: Score 95 =>", calculate_grade(95))  
# EXPECTED: A

# TEST CASE 2
print("Test 2: Score 73.5 =>", calculate_grade(73.5))  
# EXPECTED: C

# TEST CASE 3
print("Test 3: Score 56 =>", calculate_grade(56))  
# EXPECTED: F