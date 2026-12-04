import random

from Domain.gradedto import GradeDTO
from Domain.student import Student
from Repository.lab_problem_list import LabProblemRepository
from Repository.students_list import StudentsRepository
from Validations.grade_validations import GradeValidations


class GradesService:
    def assign_problem(self, repo, lab_repo, grades_repo, student_id, lab_problem):
        """
        Functie care apeleaza metoda repo_assign_problem
        :param grades_repo: lista de note
        :param student_id: id-ul studentului caruia i se asigneaza problema lab-problem
        :param lab_problem: problema care se asigneaza
        :return: None
        """
        student = repo.repo_search_students(student_id)
        lab_p = lab_repo.repo_search_lab_problem(lab_problem)
        grades_repo.repo_assign_problem(student, lab_p)

    def grade_assigned_problem(self, repo, lab_repo, grades_repo, student_id, lab_problem, grade):
        """
        Functie care apela metoda repo_grade_assigned_problem
        :param repo: lista de studenti
        :param lab_repo: lista de probleme de laborator
        :param grades_repo: lista de note
        :param student_id: id-ul studentului notat
        :param lab_problem: nr problemei notate
        :param grade: nota
        :return: None
        """
        student = repo.repo_search_students(student_id)
        lab_p = lab_repo.repo_search_lab_problem(lab_problem)
        GradeValidations().validate_grade(grade)
        grades_repo.repo_grade_assigned_problem(student, lab_p, grade)

    def remove_grade(self, repo, lab_repo, grades_repo, id, lab_problem):
        """
        Functie care sterge o asignare
        :param repo: lista de studenti
        :param lab_repo: lista de probleme de laborator
        :param grades_repo: lista de asignari
        :return: None
        """
        student = repo.repo_search_students(id)
        lab_p = lab_repo.repo_search_lab_problem(lab_problem)
        grades_repo.repo_remove_grade(student.id_student, lab_p.lab_num_problem_num)


    def add_random_grades(self, repo, lab_repo, grades_repo, num):
        """
        Functie care adauga aleatoriu asignari si note pentru studenti si probleme.
        :param repo: repository-ul folosit
        :param lab_repo: repository-ul problemelor
        :param grades_repo: repository-ul notelor
        :param num: numarul de obiecte de adaugat
        :return: None
        """
        if not isinstance(num, int) or num <= 0:
            raise ValueError("Numarul trebuie sa fie un numar natural strict pozitiv")

        ids = [s.id_student for s in repo.students]
        problems = [p.lab_num_problem_num for p in lab_repo.lab_problems]

        existing_paris = {(g.student_id, g.lab_problem_num) for g in grades_repo.grades}
        availabe_pairs = [
            (student_id, lab_problem)
            for student_id in ids
            for lab_problem in problems
            if (student_id, lab_problem) not in existing_paris
            ]

        for i in range(num):
            pair = random.choice(availabe_pairs)
            availabe_pairs.remove(pair)
            s = repo.repo_search_students(pair[0])
            p = lab_repo.repo_search_lab_problem(pair[1])
            grades_repo.repo_assign_problem(s, p)
            grades_repo.repo_grade_assigned_problem(s, p, random.randint(1, 10))
