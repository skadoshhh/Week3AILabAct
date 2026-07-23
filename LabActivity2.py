

def check_fast_lane(minutes_left, items, teacher_pass, is_cafeteria_open=True):
    # Rule Override: Global conditions (e.g., store closures) take highest priority
    if not is_cafeteria_open:
        return "Cafeteria is closed for cleaning"

    # Task 4 & Override Rule: Teacher's pass grants automatic access
    if teacher_pass:
        return "Fast lane approved (Teacher's Pass)"

    # Standard qualification rules: < 10 mins remaining AND <= 3 items
    if minutes_left < 10 and items <= 3:
        return "Fast lane approved"
    else:
        return f"Use regular line (You have {minutes_left} minutes left)"


students_in_line = [
    {"name": "Marco", "minutes_left": 8, "items": 2, "teacher_pass": False},
    {"name": "Diane", "minutes_left": 15, "items": 1, "teacher_pass": False},
    {"name": "Kyle", "minutes_left": 5, "items": 6, "teacher_pass": False},
    {"name": "Ella", "minutes_left": 20, "items": 5, "teacher_pass": True},
]

def process_cafeteria_queue():
    fast_lane_counter = 0
    print("=== Cafeteria Fast Lane Verification ===")

    for student in students_in_line:
        result = check_fast_lane(
            student["minutes_left"], 
            student["items"], 
            student["teacher_pass"]
        )

        print(f"Student: {student['name']} | Result: {result}")

        # Tally counter for approvals
        if "approved" in result.lower():
            fast_lane_counter += 1

    print("\n----------------------------------------")
    print(f"Total students approved for the fast lane today: {fast_lane_counter}")
    print("----------------------------------------")

if __name__ == "__main__":
    process_cafeteria_queue()