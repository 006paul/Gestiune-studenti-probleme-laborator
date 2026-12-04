from Domain.student import Student


class StudentsFileRepo:
    def __init__(self, file_path):
        """
        Constructorul clasei StudentsFileRepo
        :param file_path: calea fisierului
        :return: None
        """
        self.__file_path = file_path
        self.__students = self.load_file()

    def load_file(self):
        """
        Functie care citeste studentii din fisier.
        :return: lista incarcata din fisier
        """
        students_list = []
        try:
            with open(self.__file_path, "r") as file:
                for line in file:
                    if line.strip():
                        student_id, name, group = line.strip().split(",")
                        students_list.append(Student(int(student_id), name, int(group)))
        except FileNotFoundError:
            return []
        return students_list

    def save_to_file(self):
        """
        Functie care rescrie fisierul cu studentii curenti.
        :return: None
        """
        with open(self.__file_path, "w") as file:
            for student in self.__students:
                file.write(f"{student.id_student},{student.name},{student.group}\n")

    def append_to_file(self, student):
        """
        Functie care adauga un student la sfarsitul fisierului.
        :param student: studentul folosit
        :return: None
        """
        with open(self.__file_path, "a") as file:
            file.write(f"{student.id_student},{student.name},{student.group}\n")

    def repo_add_student(self, student):
        """
        Functie care adauga un student nou si il salveaza in fisier.
        :param student: studentul folosit
        :return: None
        """
        if any(s.id_student == student.id_student for s in self.__students):
            raise ValueError("Studentul exista deja")
        self.__students.append(student)
        self.append_to_file(student)

    def repo_remove_student(self, student_id):
        """
        Functie care sterge studentul indicat si salveaza lista actualizata.
        :param student_id: ID-ul studentului
        :return: None
        """
        for s in self.__students:
            if s.id_student == student_id:
                self.__students.remove(s)
                self.save_to_file()
                return
        raise ValueError("Studentul nu exista")

    def repo_modify_students(self, student : Student):
        """
        Functie care modifica datele studentului si salveaza lista actualizata.
        :param student: studentul folosit
        :return: None
        """
        for s in self.__students:
            if s.id_student == student.id_student:
                s.name = student.name
                s.group = student.group
                self.save_to_file()
                return
        raise ValueError("Studentul nu exista")

    def repo_search_students(self, student_id):
        """
        Functie care cauta studentul dupa ID.
        :param student_id: ID-ul studentului
        :return: studentul cautat
        """
        for s in self.__students:
            if s.id_student == student_id:
                return s
        raise ValueError("Studentul nu exista")

    @property
    def students(self):
        """
        Getter pentru students
        :return: lista de studenti
        """
        return self.__students

    def repo_save_data_to_file(self, current_student_list):
        """
        Functie care salveaza in fisier lista de studenti primita.
        :param current_student_list: lista curenta de studenti
        :return: None
        """
        with open(self.__file_path, "w") as file:
            for student in current_student_list:
                file.write(f"{student.id_student},{student.name},{student.group}\n")






