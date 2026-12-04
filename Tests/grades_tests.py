import unittest
from datetime import date

from Business.grade_service import GradesService
from Business.lab_problem_services import LabProblemService
from Business.student_services import StudentsService
from Domain.gradedto import GradeDTO
from Domain.grades import Grade
from Domain.lab_problem import LabProblem
from Domain.student import Student
from Repository.grades_list import GradeRepository
from Repository.lab_problem_list import LabProblemRepository
from Repository.students_list import StudentsRepository
from Validations.grade_validations import GradeValidations


class GradesTests(unittest.TestCase):
    def setUp(self):
        """
        Functie care pregateste datele pentru test
        :return: None
        """
        self.test_grades_repo = GradeRepository([GradeDTO(1, "lab1-p1", None),
                                            GradeDTO(1, "lab1-p2", None),
                                            GradeDTO(3, "lab1-p3", 5)])
    def test_grade_dto(self):
        """
        Functie care testeaza constructorul clasei grade si getters
        :return: None
        """
        grade = GradeDTO(1, "lab1-p1", 7)
        self.assertEqual(grade.student_id, 1)
        self.assertEqual(grade.lab_problem_num, "lab1-p1")
        self.assertEqual(grade.grade, 7)

    def test_grade_setters_dto(self):
        """
        Functie care testeaza grade setters
        :return: None
        """
        grade = GradeDTO(1, "lab1-p1", 7)
        with self.assertRaises(ValueError):
            grade.grade = "abc"
        with self.assertRaises(ValueError):
            grade.grade = -10
        with self.assertRaises(ValueError):
            grade.grade = 11
        grade.lab_problem_num = "lab1-p2"
        grade.grade = 9
        self.assertEqual(grade.lab_problem_num, "lab1-p2")
        self.assertEqual(grade.grade, 9)

    def test_grades_repo(self):
        """
        Functie care testeaza GradeRepository
        :return: None
        """
        self.assertEqual(len(self.test_grades_repo.grades), 3)

    def test_grade_validation(self):
        """
        Functie care testeaza functia grade_validation
        :return: None
        """
        with self.assertRaises(ValueError):
            GradeValidations().validate_grade(11)
        self.assertEqual(GradeValidations().validate_grade(7.5), None)

    def test_repo_assgin_lab_problem(self):
        """
        Functie care testeaza repo_assgin_lab_problem
        :return: None
        """
        student = Student(1, "paul", 216)
        lab_p = LabProblem("lab1-p2", "descriere", date(2028, 11, 17))
        test_grade_repo = GradeRepository([])
        test_grade_repo.repo_assign_problem(student, lab_p)
        self.assertEqual(len(test_grade_repo.grades), 1)

        with self.assertRaises(ValueError):
            test_grade_repo.repo_assign_problem(student, lab_p)



    def test_repo_grade_assigned_problem(self):
        """
        Functie care testeaza repo_grade_assigned_problem
        :return: None
        """
        student = Student(1, "paul", 216)
        lab_p1 = LabProblem("lab1-p1", "descriere", date(2028, 11, 17))
        lab_p2 = LabProblem("lab1-p10", "descriere", date(2028, 11, 17))
        self.assertEqual(self.test_grades_repo.grades[0].grade, None)
        self.test_grades_repo.repo_grade_assigned_problem(student, lab_p1, 10)
        self.assertEqual(self.test_grades_repo.grades[0].grade, 10)

        with self.assertRaises(ValueError):
            self.test_grades_repo.repo_grade_assigned_problem(student, lab_p2, 10)

    def test_repo_remove_student_grades(self):
        """
        Functie care testeaza repo_remove_student_grades
        :return: None
        """
        self.test_grades_repo.repo_remove_student_grades(1)
        self.assertEqual(len(self.test_grades_repo.grades), 1)

    def test_repo_remove_lab_problem_grades(self):
        """
        Functie care testeaza remove_lab_problem_grades
        :return: None
        """
        self.test_grades_repo.repo_remove_lab_problem_grades("lab1-p1")
        self.assertEqual(len(self.test_grades_repo.grades), 2)

    def test_repo_rename_problem_grades(self):
        """
        Functie care testeaza repo_rename_problem_grades
        :return: None
        """
        self.test_grades_repo.repo_rename_problem_grades("lab1-p1", "lab1-p5")
        self.assertEqual(self.test_grades_repo.grades[0].lab_problem_num, "lab1-p5")

    def test_assign_lab_problem(self):
        """
        Functie care testeaza assign_lab_problem
        :return: None
        """
        test_repo = StudentsRepository([Student(4, "marian", 216)])
        test_lab_repo = LabProblemRepository([LabProblem("lab5-p5", "problema 5", date(2028, 11, 17))])
        GradesService().assign_problem(test_repo, test_lab_repo, self.test_grades_repo, 4, "lab5-p5")
        self.assertEqual(len(self.test_grades_repo.grades), 4)

        with self.assertRaises(ValueError):
            GradesService().assign_problem(test_repo, test_lab_repo, self.test_grades_repo, 4, "lab5-p5")

    def test_grade_assigned_problem(self):
        """
        Functie care testeaza grade_assigned_problem
        :return: None
        """
        test_repo = StudentsRepository([Student(4, "marian", 216)])
        test_lab_repo = LabProblemRepository([LabProblem("lab5-p5", "problema 5", date(2028, 11, 17))])
        GradesService().assign_problem(test_repo, test_lab_repo, self.test_grades_repo, 4, "lab5-p5")
        GradesService().grade_assigned_problem(test_repo, test_lab_repo, self.test_grades_repo, 4, "lab5-p5", 10)
        self.assertEqual(len(self.test_grades_repo.grades), 4)
        self.assertEqual(self.test_grades_repo.grades[3].grade, 10)

        with self.assertRaises(ValueError):
            GradesService().grade_assigned_problem(test_repo, test_lab_repo, self.test_grades_repo, 4, "lab5-p1", 4)

    def test_repo_search_grade(self):
        """
        Functie care testeaza repo_search_grade
        :return: None
        """
        searched_grade = self.test_grades_repo.repo_search_grade(1, "lab1-p1")
        self.assertEqual(self.test_grades_repo.grades[0], searched_grade)

    def test_repo_remove_grade(self):
        """
        Functie care testeaza repo_remove_grade
        :return: None
        """
        self.test_grades_repo.repo_remove_grade(1, "lab1-p1")
        self.assertEqual(len(self.test_grades_repo.grades), 2)

        with self.assertRaises(ValueError):
            self.test_grades_repo.repo_remove_grade(1, "lab1-p10")

    def test_remove_grade(self):
        """
        Functie care testeaza remove_grade
        :return: None
        """
        test_repo = StudentsRepository([Student(1, "marian", 216)])
        test_lab_repo = LabProblemRepository([LabProblem("lab1-p1", "problema 1", date(2028, 11, 17))])
        GradesService().remove_grade(test_repo, test_lab_repo, self.test_grades_repo, 1, "lab1-p1")
        self.assertEqual(len(self.test_grades_repo.grades), 2)

        with self.assertRaises(ValueError):
            GradesService().remove_grade(test_repo, test_lab_repo, self.test_grades_repo, 10, "lab1-p1")

    def test_add_random_grades(self):
        """
        Functie care testeaza add_random_grades
        :return: None
        """
        test_repo = StudentsRepository([])
        test_lab_repo = LabProblemRepository([])
        StudentsService().add_random_students(test_repo, 10)
        self.assertEqual(len(test_repo.students), 10)
        LabProblemService().add_random_problems(test_lab_repo, 10)
        self.assertEqual(len(test_lab_repo.lab_problems), 10)
        with self.assertRaises(ValueError):
            GradesService().add_random_grades(test_repo, test_lab_repo, self.test_grades_repo, "abc")
        with self.assertRaises(ValueError):
            GradesService().add_random_grades(test_repo, test_lab_repo, self.test_grades_repo, -10)

        GradesService().add_random_grades(test_repo, test_lab_repo, self.test_grades_repo, 10)
        self.assertEqual(len(self.test_grades_repo.grades), 13)

    def test_str_dto(self):
        """
        Functie care testeaza str
        :return: None
        """
        grade1 = GradeDTO(5, "lab10-p10", 10)
        grade2 = GradeDTO(4, "lab11-p10", None)
        self.assertEqual(str(grade1), "ID: 5 | Problema: lab10-p10 | Nota: 10")
        self.assertEqual(str(grade2), "ID: 4 | Problema: lab11-p10 | Nota: Nenotat")

    def test_grade(self):
        """
        Functie care testeaza grade
        :return: None
        """
        grade = Grade(1, "Paul", 216, "lab1-p2", 10)
        self.assertEqual(grade.student_id, 1)
        self.assertEqual(grade.name, "Paul")
        self.assertEqual(grade.group, 216)
        self.assertEqual(grade.lab_problem, "lab1-p2")
        self.assertEqual(grade.grade, 10)

    def test_grade_setters(self):
        """
        Functie care testeaza grade setters
        :return: None
        """
        grade = Grade(1, "Paul", 216, "lab1-p2", 10)
        grade.student_id = 2
        self.assertEqual(grade.student_id, 2)
        grade.name = "andrei"
        self.assertEqual(grade.name, "andrei")
        grade.group = 210
        self.assertEqual(grade.group, 210)
        grade.lab_problem = "lab1-p3"
        self.assertEqual(grade.lab_problem, "lab1-p3")
        grade.grade = 5
        self.assertEqual(grade.grade, 5)

    def test_str(self):
        """
        Functie care testeaza str
        :return: None
        """
        grade1 = Grade(1, "Paul", 216, "lab1-p2", 10)
        grade2 = Grade(2, "Andrei", 200, "lab1-p4", None)
        self.assertEqual(str(grade1), "ID: 1 | Nume: Paul | Grupa: 216 | Problema: lab1-p2 | Nota: 10")
        self.assertEqual(str(grade2), "ID: 2 | Nume: Andrei | Grupa: 200 | Problema: lab1-p4 | Nota: Nenotat")
