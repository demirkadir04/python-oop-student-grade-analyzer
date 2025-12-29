class StudentGradeAnalyzer:
    def __init__(self, student_count):
        self.student_count = student_count
        self.grades = []
        self.total = 0
        self.max_grade = -1
        self.min_grade = 101

    def get_positive_integer(self, prompt):
        while True:
            try:
                value = int(input(prompt))
                if value > 0:
                    return value
                else:
                    print("Please enter a positive number.")
            except ValueError:
                print("Invalid input. Please enter an integer.")

    def collect_grades(self):
        for i in range(self.student_count):
            grade = self.get_positive_integer(
                f"Enter grade for student {i + 1}: "
            )
            self.grades.append(grade)
            self.total += grade

            if grade > self.max_grade:
                self.max_grade = grade

            if grade < self.min_grade:
                self.min_grade = grade

    def calculate_average(self):
        return self.total / self.student_count

    def display_results(self):
        average = self.calculate_average()

        print("\n--- Grade Analysis Results ---")
        print("Grades:", self.grades)
        print(f"Average Grade: {average:.2f}")
        print(f"Highest Grade: {self.max_grade}")
        print(f"Lowest Grade: {self.min_grade}")

        if average >= 60:
            print("Class Status: Passed ✅")
        else:
            print("Class Status: Failed ❌")


def main():
    print("=== Student Grade Analyzer (OOP) ===")

    temp = StudentGradeAnalyzer(1)
    student_count = temp.get_positive_integer(
        "Enter number of students: "
    )

    analyzer = StudentGradeAnalyzer(student_count)
    analyzer.collect_grades()
    analyzer.display_results()

    print("Program finished successfully.")


if __name__ == "__main__":
    main()
