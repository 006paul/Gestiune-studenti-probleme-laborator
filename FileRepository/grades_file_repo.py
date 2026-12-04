from Domain.gradedto import GradeDTO
from Domain.grades import Grade
from Domain.lab_problem import LabProblem
from Domain.student import Student
from Repository import grades_list


class GradesFileRepo:
    def __init__(self, file_path):
        """
        Constructorul clasei GradesFileRepo
        :param file_path: calea fisierului
        :return: None
        """
        self.__file_path = file_path
        self.__grades_list = self.load_file()

    def load_file(self):
        """
        Functie care citeste asignarile si notele din fisier.
        :return: lista incarcata din fisier
        """
        grades_list = []
        try:
            with open(self.__file_path, "r") as file:
                for line in file:
                    if line.strip():
                        student_id, lab_problem_num, grade_txt = line.strip().split(',')
                        grade = GradeDTO(int(student_id), lab_problem_num)
                        if grade_txt != "Nenotat":
                            grade.grade = float(grade_txt)
                        grades_list.append(grade)
        except FileNotFoundError:
            return []

        return grades_list

    def save_to_file(self):
        """
        Functie care rescrie fisierul cu toate asignarile si notele curente.
        :return: None
        """
        with open(self.__file_path, "w") as file:
            for grade in self.__grades_list:
                grade_str = f"{grade.grade}" if grade.grade is not None else "Nenotat"
                file.write(f"{grade.student_id},{grade.lab_problem_num},{grade_str}\n")

    def append_to_file(self, grade):
        """
        Functie care adauga o asignare la sfarsitul fisierului.
        :param grade: nota
        :return: None
        """
        with open(self.__file_path, "a") as file:
            grade_str = f"{grade.grade}" if grade.grade is not None else "Nenotat"
            file.write(f"{grade.student_id},{grade.lab_problem_num},{grade_str}\n")

    def repo_assign_problem(self, student : Student, lab_problem : LabProblem):
        """
        Functie care asigneaza o problema unui student si salveaza asignarea.
        :param student: studentul folosit
        :param lab_problem: problema de laborator
        :return: None
        """
        for grade in self.__grades_list:
            if grade.student_id == student.id_student and grade.lab_problem_num == lab_problem.lab_num_problem_num:
                raise ValueError("Studentul are deja problema asignata")

        assigned_problem = GradeDTO(student.id_student, lab_problem.lab_num_problem_num)
        self.__grades_list.append(assigned_problem)
        self.append_to_file(assigned_problem)

    def repo_grade_assigned_problem(self, student : Student, lab_problem : LabProblem, grade):
        """
        Functie care atribuie o nota unei probleme asignate si salveaza schimbarea.
        :param student: studentul folosit
        :param lab_problem: problema de laborator
        :param grade: nota
        :return: None
        """
        for g in self.__grades_list:
            if g.student_id == student.id_student and g.lab_problem_num == lab_problem.lab_num_problem_num:
                g.grade = grade
                self.save_to_file()
                return
        raise ValueError("Studentul nu are problema asignata")

    def repo_remove_student_grades(self, student_id):
        """
        Functie care sterge din fisier asignarile studentului indicat.
        :param student_id: ID-ul studentului
        :return: None
        """
        self.__grades_list = [g for g in self.__grades_list if g.student_id != student_id]
        self.save_to_file()

    def repo_remove_lab_problem_grades(self, lab_problem_num):
        """
        Functie care sterge din fisier asignarile problemei indicate.
        :param lab_problem_num: numarul problemei de laborator
        :return: None
        """
        self.__grades_list = [g for g in self.__grades_list if g.lab_problem_num != lab_problem_num]
        self.save_to_file()

    def repo_rename_problem_grades(self, old_num, new_num):
        """
        Functie care schimba numarul problemei in asignarile existente.
        :param old_num: numarul vechi al problemei
        :param new_num: numarul nou al problemei
        :return: None
        """
        for grade in self.__grades_list:
            if grade.lab_problem_num == old_num:
                grade.lab_problem_num = new_num
                self.save_to_file()

    def repo_search_grade(self, student_id, lab_problem_num):
        """
        Functie care cauta nota studentului la problema indicata.
        :param student_id: ID-ul studentului
        :param lab_problem_num: numarul problemei de laborator
        :return: nota cautata sau None daca nu exista
        """
        for grade in self.__grades_list:
            if grade.student_id == student_id and grade.lab_problem_num == lab_problem_num:
                return grade
        return None

    def repo_remove_grade(self, student_id, lab_problem_num):
        """
        Functie care sterge asignarea studentului la problema indicata.
        :param student_id: ID-ul studentului
        :param lab_problem_num: numarul problemei de laborator
        :return: None
        """
        for grade in self.__grades_list:
            if grade.student_id == student_id and grade.lab_problem_num == lab_problem_num:
                self.__grades_list.remove(grade)
                self.save_to_file()
                return
        raise ValueError("Asignarea nu exista")

    @property
    def grades(self):
        """
        Getter pentru grades
        :return: lista de note si asignari
        """
        return self.__grades_list

    def repo_save_data_to_file(self, current_grades):
        """
        Functie care salveaza in fisier lista de asignari primita.
        :param current_grades: lista curenta de asignari si note
        :return: None
        """
        with open(self.__file_path, "w") as file:
            for grade in current_grades:
                grade_str = f"{grade.grade}" if grade.grade is not None else "Nenotat"
                file.write(f"{grade.student_id},{grade.lab_problem_num},{grade_str}\n")