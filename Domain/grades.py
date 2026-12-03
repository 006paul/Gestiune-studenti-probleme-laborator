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
        """
        Getter pentru student_id
        :return: student_id
        """
        return self.__student_id

    @student_id.setter
    def student_id(self, student_id):
        """
        Setter pentru student_id
        :param student_id: id ul studentului
        :return: None
        """
        self.__student_id = student_id

    @property
    def name(self):
        """
        Getter pentru name
        :return: name
        """
        return self.__name

    @name.setter
    def name(self, name):
        """
        Setter pentru name
        :param name: numele studentului
        :return: None
        """
        self.__name = name

    @property
    def group(self):
        """
        Getter pentru group
        :return: group
        """
        return self.__group

    @group.setter
    def group(self, group):
        """
        Setter pentru group
        :param group: grupa studentului
        :return: None
        """
        self.__group = group

    @property
    def lab_problem(self):
        """
        Getter pentru lab_problem
        :return: lab_problem
        """
        return self.__lab_problem

    @lab_problem.setter
    def lab_problem(self, lab_problem):
        """
        Setter pentru lab_problem
        :param lab_problem: problema de laborator
        :return: None
        """
        self.__lab_problem = lab_problem

    @property
    def grade(self):
        """
        Getter pentru grade
        :return: grade
        """
        return self.__grade

    @grade.setter
    def grade(self, grade):
        """
        Setter pentru grade
        :param grade: nota
        :return: None
        """
        self.__grade = grade

    def __str__(self):
        """
        Functie de afisare
        :return: Datele studentului
        """
        grade_str = f"{self.__grade}" if self.__grade is not None else "Nenotat"
        return f"ID: {self.__student_id} | Nume: {self.__name} | Grupa: {self.__group} | Problema: {self.__lab_problem} | Nota: {grade_str}"
