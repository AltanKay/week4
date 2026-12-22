class School:
    def __init__(self, name: str, foundation_year: int):
        self.name = name
        self.foundation_year = foundation_year
        self.students: list[dict[str, str]] = []
        self.teachers: dict[str, str] = {}

    def add_new_student(self, student_name: str, student_class: str) -> None:
        self.students.append({"name": student_name, "class": student_class})

    def add_new_teacher(self, teacher_name: str, branch: str) -> None:
        self.teachers[teacher_name] = branch

    def view_student_list(self) -> None:
        print(f"--- {self.name} Students ---")
        if not self.students:
            print("No students enrolled yet.")
            return
        for student in self.students:
            print(f"- {student['name']} (Class: {student['class']})")

    def view_teacher_list(self) -> None:
        print(f"--- {self.name} Teachers ---")
        if not self.teachers:
            print("No teachers assigned yet.")
            return
        for teacher_name, branch in self.teachers.items():
            print(f"- {teacher_name} (Branch: {branch})")


# Example usage
school = School("Anatolia High School", 1998)
school.add_new_student("Elif Kaya", "10-A")
school.add_new_student("Mert Demir", "11-B")

school.add_new_teacher("Selin Yılmaz", "Mathematics")
school.add_new_teacher("Can Arslan", "Physics")

school.view_student_list()
school.view_teacher_list()