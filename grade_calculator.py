def calculate_grade(marks):
    """Function to calculate grade and return grade + message"""
    if 90 <= marks <= 100:
        return "A", "Excellent work! Keep shining! 🌟"
    elif 80 <= marks <= 89:
        return "B", "Very Good! Keep it up! 👍"
    elif 70 <= marks <= 79:
        return "C", "Good job! You can do even better! 😊"
    elif 60 <= marks <= 69:
        return "D", "You passed! Keep working hard! 💪"
    else:
        return "F", "Don't give up! Try again! 🔄"
def get_valid_marks():
    """Function to validate marks input"""
    while True:
        try:
            marks = int(input("Enter marks (0-100): "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("❌ Marks must be between 0 and 100. Try again.")
        except ValueError:
            print("❌ Invalid input! Please enter a number.")
def main():
    print("🎓 STUDENT GRADE CALCULATOR")
    print("-" * 30)
    name = input("Enter student name: ").upper()
    marks = get_valid_marks()
    grade, message = calculate_grade(marks)
    print("\n📊 RESULT FOR", name)
    print("-" * 30)
    print(f"Marks: {marks}/100")
    print(f"Grade: {grade}")
    print(f"Message: {message}")
if __name__ == "__main__":
    main()