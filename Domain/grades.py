class Grade:
    def __init__(self, student_id, name, group, lab_problem, grade):
        """
        Constructorul clasei Grade
        :param student_id: id ul studentului
        :param name: numele studentului
        :param group: grupa studentului
        :param lab_problem: numarul problemei de laborator
        :param grade: nota
        """
        self.__student_id = student_id
        self.__name = name
        self.__group = group
        self.__lab_problem = lab_problem
        self.__grade = grade

    @property
    def student_id(self):
        return self.__student_id

    @student_id.setter
    def student_id(self, student_id):
        self.__student_id = student_id

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, name):
        self.__name = name

    @property
    def group(self):
        return self.__group

    @group.setter
    def group(self, group):
        self.__group = group

    @property
    def lab_problem(self):
        return self.__lab_problem

    @lab_problem.setter
    def lab_problem(self, lab_problem):
        self.__lab_problem = lab_problem

    @property
    def grade(self):
        return self.__grade

    @grade.setter
    def grade(self, grade):
        self.__grade = grade

    def __str__(self):
        grade_str = f"{self.__grade}" if self.__grade is not None else "Nenotat"
        return f"ID: {self.__student_id} | Nume: {self.__name} | Grupa: {self.__group} | Problema: {self.__lab_problem} | Nota: {grade_str}"
