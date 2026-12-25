class Section:
    def __init__(self, name, trener, max_places):
        self.name = name
        self.trener = trener
        self.max_places = max_places
        self.students = []

    def free(self):
        return self.max_places - len(self.students)
