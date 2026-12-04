import unittest
from Business.lab_problem_services import LabProblemService
from Domain.gradedto import GradeDTO
from Domain.lab_problem import LabProblem
from datetime import date
from Repository.grades_list import GradeRepository
from Repository.lab_problem_list import LabProblemRepository
from Validations.lab_problem_validations import LabProblemValidations


class LabProblemTests(unittest.TestCase):
    def setUp(self):
        """
        Functie care pregateste datele pentru test
        :return: None
        """
        self.test_lab_repo_list = LabProblemRepository([LabProblem("lab1-p2", "A doua problema", date(2027, 11, 17)),
                                                   LabProblem("lab2-p1", "Prima problema", date(2027, 12, 17)),
                                                   LabProblem("lab2-p3", "A treia problema", date(2028, 11, 17))])
    def test_lab_problem(self):
        """
        Functie care testeaza clasa LabProblem si getters pt LabProblem
        :return: None
        """
        lab_problem = LabProblem("lab1-p2", "A doua problema", date(2027, 11, 17))
        self.assertEqual(lab_problem.lab_num_problem_num, "lab1-p2")
        self.assertEqual(lab_problem.description, "A doua problema")
        self.assertEqual(lab_problem.deadline, date(2027, 11, 17))

    def test_lab_problem_setters(self):
        """
        Functie care testeaza setters pt LabProblem
        :return: None
        """
        lab_problem = LabProblem("lab1-p2", "A doua problema", date(2027, 11, 17))
        lab_problem.lab_num_problem_num = "lab1-p3"
        lab_problem.description = "A treia problema"
        lab_problem.deadline = date(2028, 11, 17)
        self.assertEqual(lab_problem.lab_num_problem_num, "lab1-p3")
        self.assertEqual(lab_problem.description, "A treia problema")
        self.assertEqual(lab_problem.deadline, date(2028, 11, 17))

    def test_lab_repo(self):
        """
        Functie care testeaza clasa LabProblemRepository si getters LabProblemRepository
        :return: None
        """
        self.assertEqual(len(self.test_lab_repo_list.lab_problems), 3)
        self.assertEqual(self.test_lab_repo_list.lab_problems[0].lab_num_problem_num, "lab1-p2")
        self.assertEqual(self.test_lab_repo_list.lab_problems[0].description, "A doua problema")
        self.assertEqual(self.test_lab_repo_list.lab_problems[0].deadline, date(2027, 11, 17))

    def test_repo_add_lab_problem(self):
        """
        Functie care testeaza repo_add_lab_problem
        :return: None
        """
        lab_problem = LabProblem("lab3-p1", "l3p1", date(2027, 11, 17))
        self.test_lab_repo_list.repo_add_lab_problem(lab_problem)
        self.assertEqual(len(self.test_lab_repo_list.lab_problems), 4)

    def test_repo_remove_lab_problem(self):
        """
        Functie care testeaza repo_remove_lab_problem
        :return: None
        """
        self.test_lab_repo_list.repo_remove_lab_problem("lab2-p3")
        self.assertEqual(len(self.test_lab_repo_list.lab_problems), 2)

    def test_add_lab_problem(self):
        """
        Functie care testeaza add_problem
        :return: None
        """
        test_lab_p = LabProblem("lab3-p1", "l3p1", date(2027, 11, 17))
        LabProblemService().add_lab_problem(self.test_lab_repo_list, test_lab_p.lab_num_problem_num, test_lab_p.description, test_lab_p.deadline)
        self.assertEqual(len(self.test_lab_repo_list.lab_problems), 4)

        invalid_lab_p = LabProblem("123", "l3p1", date(2028, 11, 17))
        with self.assertRaises(ValueError):
            LabProblemService().add_lab_problem(self.test_lab_repo_list, invalid_lab_p.lab_num_problem_num, invalid_lab_p.description, invalid_lab_p.deadline)
        invalid_lab_p2 = LabProblem("lab1-p2", "l3p1", date(2028, 11, 17))
        with self.assertRaises(ValueError):
            LabProblemService().add_lab_problem(self.test_lab_repo_list, invalid_lab_p2.lab_num_problem_num, invalid_lab_p2.description, invalid_lab_p2.deadline)

    def test_remove_lab_problem(self):
        """
        Functie care testeaza remove_lab_problem
        :return: None
        """
        test_grades_repo = GradeRepository([
            GradeDTO(1, "lab1-p2", 9.5),
            GradeDTO(2, "lab2-p3", 8.0)
        ])
        LabProblemService().remove_lab_problem(self.test_lab_repo_list, test_grades_repo, "lab2-p3")
        self.assertEqual(len(self.test_lab_repo_list.lab_problems), 2)
        self.assertEqual(len(test_grades_repo.grades), 1)

        with self.assertRaises(ValueError):
            LabProblemService().remove_lab_problem(self.test_lab_repo_list, test_grades_repo, "lab5-p3")

    def test_validate_lab_problem_num(self):
        """
        Functie care testeaza validate_lab_problem_num
        :return: None
        """
        with self.assertRaises(ValueError):
            LabProblemValidations().validate_lab_problem_num("lab-p")

        self.assertEqual(LabProblemValidations().validate_lab_problem_num("lab1-p1"), None)

    def test_validate_lab_problem(self):
        """
        Functie care testeaza validate_lab_problem
        :return: None
        """
        lab_p = LabProblem("lab-p1", "l3p1", date(2027, 11, 17))
        with self.assertRaises(ValueError):
            LabProblemValidations().validate_lab_problem(lab_p)

        valid_lab_p = LabProblem("lab2-p1", "l3p1", date(2028, 11, 17))
        self.assertEqual(LabProblemValidations().validate_lab_problem(valid_lab_p), None)

    def test_modify_lab_problem(self):
        """
        Functie care testeaza modify_lab_problem
        :return: None
        """
        test_grades_repo = GradeRepository([
            GradeDTO(1, "lab1-p2", 9.5),
            GradeDTO(2, "lab2-p3", 8.0)])
        LabProblemService().modify_lab_problem(self.test_lab_repo_list, test_grades_repo, "lab2-p3", "lab3-p2", "problema 2", date(2028, 11, 17))
        self.assertEqual(self.test_lab_repo_list.lab_problems[2].lab_num_problem_num, "lab3-p2")
        self.assertEqual(self.test_lab_repo_list.lab_problems[2].description, "problema 2")
        self.assertEqual(self.test_lab_repo_list.lab_problems[2].deadline, date(2028, 11, 17))
        self.assertEqual(test_grades_repo.grades[1].lab_problem_num, "lab3-p2")

        with self.assertRaises(ValueError):
            LabProblemService().modify_lab_problem(self.test_lab_repo_list, test_grades_repo, "lab10-p3", "lab3-p2", "problema 2", date(2028, 11, 17))


    def test_repo_modify_lab_problem(self):
        """
        Functie care testeaza repo_modify_lab_problem
        :return: None
        """
        lab_problem = LabProblem("lab2-p2", "A doua problema lab2", date(2028, 11, 17))
        self.test_lab_repo_list.repo_modify_lab_problem("lab1-p2", lab_problem)
        self.assertEqual(self.test_lab_repo_list.lab_problems[0].lab_num_problem_num, "lab2-p2")
        self.assertEqual(self.test_lab_repo_list.lab_problems[0].description, "A doua problema lab2")
        self.assertEqual(self.test_lab_repo_list.lab_problems[0].deadline, date(2028, 11, 17))

    def test_repo_search_lab_problem(self):
        """
        Functie care testeaza repo_search_lab_problem
        :return: None
        """
        searched_lab_problem = self.test_lab_repo_list.repo_search_lab_problem("lab1-p2")
        self.assertEqual(self.test_lab_repo_list.lab_problems[0], searched_lab_problem)

    def test_search_lab_problem(self):
        """
        Functie care testeaza search_lab_problem
        :return: None
        """
        searched_lab_problem = LabProblemService().search_lab_problem(self.test_lab_repo_list, "lab1-p2")
        self.assertEqual(self.test_lab_repo_list.lab_problems[0], searched_lab_problem)

        with self.assertRaises(ValueError):
            invalid_problem = LabProblemService().search_lab_problem(self.test_lab_repo_list, "lab10-p2")

    def test_str(self):
        """
        Functie care testeaza str
        :return: None
        """
        lab_p = LabProblem("lab1-p1", "l1p1", date(2028, 11, 17))
        self.assertEqual(str(lab_p), "Problema: lab1-p1 | Descriere: l1p1 | Deadline: 17/11/2028")