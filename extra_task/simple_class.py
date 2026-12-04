class Student:
    """Простий клас, який описує студента."""

    def __init__(self, name: str, group: str, course: int) -> None:
        """Конструктор класу.
        Викликається автоматично під час створення об'єкта
        та ініціалізує його початкові атрибути.
        """
        self.name = name
        self.group = group
        self.course = course

    def show_info(self) -> str:
        """Метод для виведення інформації про студента."""
        return f"Студент: {self.name} | Група: {self.group} | Курс: {self.course}"


# Створення об'єкта (екземпляра) класу Student
student_1 = Student("Арсен Шульга", "КН-32", 3)
student_2 = Student("Олена Коваленко", "КН-32", 3)

# Перевірка атрибутів і виклик методу об'єкта
print(student_1.show_info())
print(student_2.show_info())
print(f"Ім'я першого об'єкта: {student_1.name}")
print(f"Тип створеного об'єкта: {type(student_1)}")
