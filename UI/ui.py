from Business.grade_service import GradesService
from Business.lab_problem_services import LabProblemService
from Business.statistics_service import StatisticsService
from Business.student_services import StudentsService
from datetime import datetime

from Domain.gradedto import GradeDTO
from Domain.grades import Grade
from Domain.student import Student
from FileRepository.grades_file_repo import GradesFileRepo
from FileRepository.lab_problems_file_repo import LabProblemsFileRepo
from FileRepository.students_file_repo import StudentsFileRepo
from Repository.grades_list import GradeRepository
from Repository.students_list import StudentsRepository


class UI:
    def ui_print_all_students(self, repo):
        """
        Functie care afiseaza toti studentii
        :param repo: Lista de studenti
        :return: None
        """
        for student in repo.students:
            print(student)

    def ui_print_all_lab_problems(self, lab_repo):
        """
        Functie care afiseaza toate problemele de laborator
        :param lab_repo: lista de probleme de laborator
        :return: None
        """
        for problem in lab_repo.lab_problems:
            print(problem)

    def ui_print_grades_list(self, repo, lab_repo, grade_repo):
        """
        Functie care afiseaza toate problemele de laborator asignate
        :param repo: lista de studenti
        :param lab_repo: lista de probleme de laborator
        :param grade_repo: lista de note
        :return: None
        """
        for grade in grade_repo.grades:
            student = repo.repo_search_students(grade.student_id)
            lab = lab_repo.repo_search_lab_problem(grade.lab_problem_num)
            student_with_grade = Grade(student.id_student, student.name, student.group, lab.lab_num_problem_num, grade.grade)
            print(student_with_grade)

    def ui_add_student(self, repo):
        """
        Functie care initializeaza adaugarea unui student in lista de studenti
        :param repo: lista de studenti
        :return: None
        """
        try:
            id_student = int((input("Dati ID-ul studentului: ")).strip())
            name_student = (input("Dati numele studentului: ")).strip()
            group_student = int((input("Dati grupa studentului: ")).strip())
            StudentsService().add_student(repo, id_student, name_student, group_student)
        except ValueError as e:
            print(f"Eroare: \n{e}")

    def ui_add_lab_problem(self, lab_repo):
        """
        Functie care initializeaza adaugarea unei porbleme de laborator
        :param lab_repo: lista de probleme de laborator
        :return: None
        """
        try:
            lab_num_lab_problem = input("Dati numarul laboratorului si al problemei (labX-pY): ").lower().strip()
            description = input("Dati descierea problemei: ").strip()
            deadline = input("Dati deadline-ul (zz/ll/aaaa): ").strip()
            deadline_date = datetime.strptime(deadline, "%d/%m/%Y").date()
            LabProblemService().add_lab_problem(lab_repo, lab_num_lab_problem, description, deadline_date)
        except ValueError as e:
            print(f"Eroare: \n{e}")

    def ui_remove_student(self, repo, grade_repo):
        """
        Functie care initiaza stergerea unui student din lista de studenti
        :param repo: lista de studenti
        :return: None
        """
        try:
            id_to_remove = int((input("Dati ID-ul studentului pe care doriti sa-l stergeti: ")).strip())
            StudentsService().remove_student(repo, grade_repo, id_to_remove)
        except ValueError as e:
            print(f"Eroare: \n{e}")

    def ui_remove_lab_problem(self, lab_repo, grades_repo):
        """
        Funcite care initiaza stergerea unei probleme din lista de probleme de laborator lab_repo
        :param lab_repo: lista de probleme de laborator
        :return: None
        """
        try:
            p_to_remove = input("Dati numarul laboratorului si numarul problemei pe care doriti sa-l stergeti (labX-pY): ").lower().strip()
            LabProblemService().remove_lab_problem(lab_repo, grades_repo, p_to_remove)
        except ValueError as e:
            print(f"Eroare: \n{e}")

    def ui_modify_student_by_id(self, repo):
        """
        Functie care initializeaza modificarea unui student din lista de studenti
        :param repo: lista de studenti
        :return: None
        """
        try:
            s_to_modify = int(input("Dati ID-ul studentului pe care vreti sa-l modificati: ").strip())
            try:
                name_student = (input("Dati numele studentului: ")).strip()
                group_student = int((input("Dati grupa studentului: ")).strip())
                StudentsService().modify_student(repo, s_to_modify, name_student, group_student)
            except ValueError as e:
                print(f"Eroare: \n{e}")
        except ValueError as e:
            print(f"Eroare: \n{e}")

    def ui_modify_lab_problem(self, lab_repo, grades_repo):
        """
        Fucntie care initializeaza modificarea unei probleme din lista de probleme de laborator lab_repo
        :param lab_repo: lista de probleme de laborator
        :return: None
        """
        try:
            p_to_modify = input("Dati numarul laboratorului si problemei pe care vreti sa o modificati (labX-pY): ").lower().strip()
            try:
                lab_num_lab_problem = input("Dati numarul laboratorului si al problemei (labX-pY): ").lower().strip()
                description = input("Dati descierea problemei: ").strip()
                deadline = input("Dati deadline-ul (zz/ll/aaaa): ").strip()
                deadline_date = datetime.strptime(deadline, "%d/%m/%Y").date()
                LabProblemService().modify_lab_problem(lab_repo, grades_repo, p_to_modify, lab_num_lab_problem, description, deadline_date)
            except ValueError as e:
                print(f"Eroare: \n{e}")
        except ValueError as e:
            print(f"Eroare: \n{e}")

    def ui_search_students(self, repo):
        """
        Functie care initializeaza cautarea unui student
        :param repo: lista de studenti
        :return: None
        """
        try:
            student_id = int(input("Dati ID-ul studentului pe care doriti sa-l cautati: ").strip())
            student = StudentsService().search_students(repo, student_id)
            print(student)
        except ValueError as e:
            print(f"Eroare: \n{e}")

    def ui_search_lab_problem(self, lab_repo):
        """
        Functie care initializeaza cautarea unei probleme de laborator
        :param lab_repo: lista de probleme de laborator
        :return: None
        """
        try:
            lab_num_problem_num = input("Dati numarul problemei de laborator pe care doriti sa o cautati (labX-pY): ").lower().strip()
            lab_p = LabProblemService().search_lab_problem(lab_repo, lab_num_problem_num)
            print(lab_p)
        except ValueError as e:
            print(f"Eroare: \n{e}")

    def ui_assign_problem(self, repo, lab_repo, grades_repo):
        """
        Functie care initializeaza asignarea unei probleme unui student
        :param repo: lista de studenti
        :param lab_repo: lista de probleme de laborator
        :param grades_repo: lista de note
        :return: None
        """
        try:
            student_id = int(input("Dati ID-ul studentului caruia doriti sa-i asignati o problema: ").strip())
            lab_p = input("Dati numarul problemei pe care doriti sa i-o asignati studentului (labX-pY): ").lower().strip()
            GradesService().assign_problem(repo, lab_repo, grades_repo, student_id, lab_p)
        except ValueError as e:
            print(f"Eroare: \n{e}")

    def ui_grade_assigned_problem(self, repo, lab_repo, grades_repo):
        """
        Functie care initializeaza asignarea unei probleme unui student
        :param repo: lista de studenti
        :param lab_repo: lista de probleme de laborator
        :param grades_repo: lista de note
        :return: None
        """
        try:
            student_id = int(input("Dati ID-ul studentului pe care doriti sa-l notati: ").strip())
            lab_p = input("Dati numarul problemei (labX-pY): ").lower().strip()
            problem_grade = float(input("Dati nota: ").strip())
            GradesService().grade_assigned_problem(repo, lab_repo, grades_repo, student_id, lab_p, problem_grade)
        except ValueError as e:
            print(f"Eroare: \n{e}")

    def ui_sort_students_and_grades_by_name(self, repo, grades_repo):
        """
        Functie care afiseaza studentii sortati in ordine alfabetica
        :param repo: lista de studenti
        :param grades_repo: lista de note
        :return: None
        """
        try:
            problem = input("Dati numarul problemei (labX-pY): ").strip().lower()
            if not any(g.lab_problem_num == problem for g in grades_repo.grades):
                print("Problema nu exista sau nu este asignata")
                return
            sorted_repo = StatisticsService().sort_students_and_grades_by_name(repo)
            for student in sorted_repo:
                grade = grades_repo.repo_search_grade(student.id_student, problem)
                if grade is not None and grade.lab_problem_num == problem:
                    student_with_grade = Grade(student.id_student, student.name, student.group, grade.lab_problem_num,
                                               grade.grade)
                    print(student_with_grade)
        except ValueError as e:
            print(f"Eroare: \n{e}")

    def ui_sort_students_by_grade(self, repo, grades_repo):
        """
        Functie care afiseaza studentii sortati in ordinea descrescatoare a notelor
        :param repo: lista de studenti
        :param grades_repo: lista de note
        :return: None
        """
        try:
            problem = input("Dati numarul problemei (labX-pY): ").strip().lower()
            if not any(g.lab_problem_num == problem for g in grades_repo.grades):
                print("Problema nu exista sau nu este asignata")
                return
            sorted_repo = StatisticsService().sort_students_by_grade(repo, grades_repo, problem)
            for student, grade in sorted_repo:
                student_with_grade = Grade(student.id_student, student.name, student.group, grade.lab_problem_num, grade.grade)
                print(student_with_grade)
        except ValueError as e:
            print(f"Eroare: \n{e}")

    def ui_sort_students_by_average(self, repo, grades_repo):
        """
        Functie care afiseaza studentii cu media mai mica ca 5
        :param repo: lista de studenti
        :param grades_repo: lista de note
        :return: None
        """
        try:
            sorted_repo = StatisticsService().students_with_average_less_than_five(repo, grades_repo)
            for student, average in sorted_repo:
                print(f"Nume: {student.name} | Media: {average}")
        except ValueError as e:
         print(f"Eroare: \n{e}")

    def ui_sort_students_by_average_greater_than_five(self, repo, grades_repo):
        try:
            sorted_repo = StatisticsService().students_with_average_greater_than_five(repo, grades_repo)
            for student, average in sorted_repo:
                print(f"Nume: {student.name} | Media: {average}")
        except ValueError as e:
            print(f"Eroare: \n{e}")
    def ui_remove_grades(self, repo, lab_repo, grades_repo):
        """
        Functie care intializeaza stergerea unei asignari
        :param repo: lista de studenti
        :param lab_repo: lista de probleme de laborator
        :param grades_repo: lista de asignari
        :return: None
        """
        try:
            id = int(input("Dati id-ul studentului: ").strip())
            lab_problem = input("Dati numarul problemei (labX-pY): ").strip().lower()
            GradesService().remove_grade(repo, lab_repo, grades_repo, id, lab_problem)
        except ValueError as e:
            print(f"Eroare: \n{e}")

    def ui_add_random_obj(self, repo, lab_repo, grades_repo):
        """
        Functie care citeste numarul si adauga obiecte generate aleatoriu.
        :param repo: repository-ul folosit
        :param lab_repo: repository-ul problemelor
        :param grades_repo: repository-ul notelor
        :return: None
        """
        num = int(input("Dati un numar naturla strict pozitiv (nr de obiecte pe care vreti sa le adaugati): "))
        StudentsService().add_random_students(repo, num)
        LabProblemService().add_random_problems(lab_repo, num)
        GradesService().add_random_grades(repo, lab_repo, grades_repo, num)

    def ui_save_data_to_file(self, repo, lab_repo, grades_repo):
        """
        Functie care salveaza studentii, problemele si notele in fisiere.
        :param repo: repository-ul folosit
        :param lab_repo: repository-ul problemelor
        :param grades_repo: repository-ul notelor
        :return: None
        """
        StudentsFileRepo("students.csv").repo_save_data_to_file(repo.students)
        LabProblemsFileRepo("lab_problems.csv").repo_save_data_to_file(lab_repo.lab_problems)
        GradesFileRepo("grades.csv").repo_save_data_to_file(grades_repo.grades)

    def ui_menu(self):
        """
        Functie care afiseaza meniul aplicatiei
        :return: None
        """
        print("----------------------------------------------------- \n"
              "0: Adauga n obiecte aleatorii in lista \n"
              "1: Afiseaza toti studentii \n"
              "2: Afiseaza toate problemele de laborator \n"
              "3: Adauga un student \n"
              "4: Sterge un student \n"
              "5: Modifica un student (dupa ID) \n"
              "6: Cauta un student (dupa ID) \n"
              "7: Adauga o problema de laborator \n"
              "8: Sterge o problema de laborator \n"
              "9: Modifica o problema de laborator \n"
              "10: Cauta o problema de laborator \n"
              "11: Afiseaza toti studentii cu probleme asignate \n"
              "12: Asigneaza o problema de laborator unui student \n"
              "13: Noteza un student \n"
              "14: Sterge o asignare \n"
              "15: Statistica: afiseaza studentii si notele lor in ordine alfabetica \n"
              "16: Statistica: afiseaza studentii si notele lor in ordinea descrescatoare a notelor \n"
              "17: Statistica: afiseaza studentii cu media sub 5 \n"
              "18: Statistica: afiseaza studentii cu media peste 5 \n"
              "19: Salvati datele curente in fisier \n"
              "exit: Opreste programul \n"
              "-----------------------------------------------------")

    def ui_run_console(self, command, repo, lab_repo, grades_repo):
        """
        Functie care ruleaza comenzile de la utilizator
        :param command: str - comanda data de utilizator
        :param repo: lista de studenti
        :param lab_repo: lista de probleme de laborator
        :param grades_repo: lista de probleme de laborator
        :return: none
        """
        student_commands = {
            "0": lambda: self.ui_add_random_obj(repo, lab_repo, grades_repo),
            "1": lambda: self.ui_print_all_students(repo),
            "3": lambda: self.ui_add_student(repo),
            "4": lambda: self.ui_remove_student(repo, grades_repo),
            "5": lambda: self.ui_modify_student_by_id(repo),
            "6": lambda: self.ui_search_students(repo),
                    }
        problem_commands = {
            "2": lambda: self.ui_print_all_lab_problems(lab_repo),
            "7": lambda: self.ui_add_lab_problem(lab_repo),
            "8": lambda: self.ui_remove_lab_problem(lab_repo, grades_repo),
            "9": lambda: self.ui_modify_lab_problem(lab_repo, grades_repo),
            "10": lambda: self.ui_search_lab_problem(lab_repo),
        }
        assignment_commands = {
            "11" : lambda:  self.ui_print_grades_list(repo, lab_repo, grades_repo),
            "12" : lambda: self.ui_assign_problem(repo, lab_repo, grades_repo),
            "13" : lambda: self.ui_grade_assigned_problem(repo, lab_repo, grades_repo),
            "14" : lambda: self.ui_remove_grades(repo, lab_repo, grades_repo),
        }
        statistics_commands = {
            "15" : lambda: self.ui_sort_students_and_grades_by_name(repo, grades_repo),
            "16": lambda: self.ui_sort_students_by_grade(repo, grades_repo),
            "17": lambda: self.ui_sort_students_by_average(repo, grades_repo),
            "18": lambda: self.ui_sort_students_by_average_greater_than_five(repo, grades_repo),
        }
        file_commands = {
            "19": lambda: self.ui_save_data_to_file(repo, lab_repo, grades_repo)
        }
        if command in student_commands:
            student_commands[command]()
        elif command in problem_commands:
            problem_commands[command]()
        elif command in assignment_commands:
            assignment_commands[command]()
        elif command in statistics_commands:
            statistics_commands[command]()
        elif command in file_commands:
            file_commands[command]()
        else:
            print("Comanda invalida")

    def ui_get_command(self):
        """
        Functie care citeste de la tastatura comanda command
        :return: command - str, comanda data de utilizator
        """
        command = (input()).strip()
        return command
