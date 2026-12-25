class Section:
    def __init__(self, name, trener, max_places):
        self.name = name
        self.trener = trener
        self.max_places = max_places
        self.students = []

    @property
    def free(self):
        return self.max_places - len(self.students)

    def add_student(self, fio, age, phone):
        self.students.append(f"{fio}, {age} лет, {phone}")

    def __str__(self):
        return f"{self.name} (тренер: {self.trener}) — свободно: {self.free}"