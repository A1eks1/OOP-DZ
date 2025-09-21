class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in lecturer.courses_attached and course in self.courses_in_progress:
            if course in lecturer.grades:
                lecturer.grades[course].append(grade)
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return (f"Имя: {self.name} \n"
                f"Фамилия: {self.surname} \n"
                f"Средняя оценка за домашние задания: {self.average_value_student():.1f}\n"
                f"Курсы в процессе изучения: {self.courses_in_progress}\n"
                f"Завершенные курсы: {self.finished_courses}")

    def average_value_student(self):
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_value_student() == other.average_value_student()

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_value_student() < other.average_value_student()

    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_value_student() <= other.average_value_student()

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []




class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def __str__(self):
        return (f"Имя: {self.name} \n"
                f"Фамилия: {self.surname} \n"
                f"Средняя оценка за лекции: {self.average_value_lecturer():.1f} ")

    def average_value_lecturer(self):
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_value_lecturer() == other.average_value_lecturer()

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_value_lecturer() < other.average_value_lecturer()

    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_value_lecturer() <= other.average_value_lecturer()


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return (f"Имя: {self.name} \n"
                f"Фамилия: {self.surname}")


def average_student_grade(students, course):
    grades = []
    for student in students:
        if course in student.grades:
            grades.extend(student.grades[course])
    return sum(grades) / len(grades) if grades else 0

def average_lecturer_grade(lecturers, course):
    grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            grades.extend(lecturer.grades[course])
    return sum(grades) / len(grades) if grades else 0




student1 = Student("Александр", "Петров", "м")
student1.finished_courses = ["Компьютерная грамотность"]
student1.courses_in_progress = ["Phyton-разработчик", "Основы SQL"]

student2 = Student("Виктория", "Кострова", "ж")
student2.finished_courses = ["Основы SQL"]
student2.courses_in_progress = ["Phyton-разработчик", "Тестировщик"]

lecturer1 = Lecturer("Виктор", "Копейкин")
lecturer1.courses_attached = ["Phyton-разработчик", "Основы SQL"]

lecturer2 = Lecturer("Сергей", "Пиняев")
lecturer2.courses_attached = ["Phyton-разработчик", "Тестировщик"]

reviewer1 = Reviewer("Анна", "Новицкая")
reviewer1.courses_attached = ["Phyton-разработчик", "Тестировщик"]

reviewer2 = Reviewer("Ольга", "Соболенко")
reviewer2.courses_attached = ["Phyton-разработчик", "Основы SQL"]




reviewer1.rate_hw(student1, "Phyton-разработчик", 9)
reviewer1.rate_hw(student2, "Тестировщик", 7)
reviewer1.rate_hw(student2, "Phyton-разработчик", 10)

reviewer2.rate_hw(student1, "Phyton-разработчик", 6)
reviewer2.rate_hw(student1, "Основы SQL", 10)
reviewer2.rate_hw(student2, "Phyton-разработчик", 6)

result_error = reviewer1.rate_hw(student1, "Курс по использованию стиральной машины", 5)

print(f"Оценки Петрова: {student1.grades}")
print(f"Оценки Костровой: {student2.grades}")
print(f"Результат ошибки: {result_error}")
print()


student1.rate_lecture(lecturer1, "Phyton-разработчик", 9)
student1.rate_lecture(lecturer1, "Основы SQL", 10)
student1.rate_lecture(lecturer2, "Phyton-разработчик", 7)

student2.rate_lecture(lecturer2, "Phyton-разработчик", 8)
student2.rate_lecture(lecturer1, "Phyton-разработчик", 10)
student2.rate_lecture(lecturer2, "Тестировщик", 7)

result_error2 = student1.rate_lecture(lecturer1, "Курс по использованию стиральной машины", 4)

print(f"Оценки Копейкина: {lecturer1.grades}")
print(f"Оценки Пиняева: {lecturer2.grades}")
print(f"Результат ошибки: {result_error2}")
print()

print(f"Средняя оценка Петрова: {student1.average_value_student():.1f}")
print(f"Средняя оценка Костровой: {student2.average_value_student():.1f}")
print(f"Средняя оценка Копейкина: {lecturer1.average_value_lecturer():.1f}")
print(f"Средняя оценка Пиняева: {lecturer2.average_value_lecturer():.1f}")
print()

print(student1)
print()
print(student2)
print()
print(lecturer1)
print()
print(lecturer2)
print()
print(reviewer1)
print()
print(reviewer2)
print()



print(student1 == student2)
print(student1 < student2)
print(student1 > student2)
print(student1 <= student2)
print(student1 >= student2)
print()
print(lecturer1 == lecturer2)
print(lecturer1 < lecturer2)
print(lecturer1 > lecturer2)
print(lecturer1 <= lecturer2)
print(lecturer1 >= lecturer2)
print()



students_list = [student1, student2]
lecturers_list = [lecturer1, lecturer2]

print(f"Средняя оценка студентов по Phyton-разработчик: {average_student_grade(students_list, 'Phyton-разработчик'):.1f}")
print(f"Средняя оценка студентов по Основы SQL: {average_student_grade(students_list, 'Основы SQL'):.1f}")
print(f"Средняя оценка лекторов по Phyton-разработчик: {average_lecturer_grade(lecturers_list, 'Phyton-разработчик'):.1f}")
print(f"Средняя оценка лекторов по Тестировщик: {average_lecturer_grade(lecturers_list, 'Тестировщик'):.1f}")

print(f"Средняя оценка студентов по использованию стиральной машины: {average_student_grade(students_list, 'Курс по использованию стиральной машины'):.1f}")
print(f"Средняя оценка лекторов по использованию стиральной машины: {average_lecturer_grade(lecturers_list, 'Курс по использованию стиральной машины'):.1f}")