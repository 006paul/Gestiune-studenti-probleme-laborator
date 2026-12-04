import tempfile
import unittest
from datetime import date
from pathlib import Path

from Domain.lab_problem import LabProblem
from FileRepository.lab_problems_file_repo import LabProblemsFileRepo
from Repository.lab_problem_list import LabProblemRepository


class LabProblemsFileTests(unittest.TestCase):
    def setUp(self):
        """
        Functie care pregateste datele pentru test
        :return: None
        """
        self.test_dir = tempfile.TemporaryDirectory()
        self.file_path = Path(self.test_dir.name) / "lab_problems_test.csv"
        self.test_repo = LabProblemsFileRepo(str(self.file_path))

    def tearDown(self):
        """
        Functie care sterge datele temporare de test
        :return: None
        """
        self.test_dir.cleanup()

    def test_add_lab_problem(self):
        """
        Functie care testeaza add lab problem
        :return: None
        """
        problem = LabProblem("lab1-p1", "Prima problema", date(2030, 5, 17))
        self.test_repo.repo_add_lab_problem(problem)

        loaded_repo = LabProblemsFileRepo(str(self.file_path))

        self.assertEqual(len(loaded_repo.lab_problems), 1)
        self.assertEqual(loaded_repo.lab_problems[0].lab_num_problem_num, "lab1-p1")
        self.assertEqual(loaded_repo.lab_problems[0].description, "Prima problema")
        self.assertEqual(loaded_repo.lab_problems[0].deadline, date(2030, 5, 17))

        with self.assertRaises(ValueError):
            self.test_repo.repo_add_lab_problem(problem)

    def test_remove_lab_problem(self):
        """
        Functie care testeaza remove lab problem
        :return: None
        """
        self.test_repo.repo_add_lab_problem(
            LabProblem("lab1-p1", "Prima problema", date(2030, 5, 17))
        )
        self.test_repo.repo_add_lab_problem(
            LabProblem("lab1-p2", "A doua problema", date(2030, 5, 18))
        )

        self.test_repo.repo_remove_lab_problem("lab1-p1")
        loaded_repo = LabProblemsFileRepo(str(self.file_path))

        self.assertEqual(len(loaded_repo.lab_problems), 1)
        self.assertEqual(loaded_repo.lab_problems[0].lab_num_problem_num, "lab1-p2")

        with self.assertRaises(ValueError):
            self.test_repo.repo_remove_lab_problem("lab9-p9")

    def test_modify_lab_problem(self):
        """
        Functie care testeaza modify lab problem
        :return: None
        """
        self.test_repo.repo_add_lab_problem(
            LabProblem("lab1-p1", "Prima problema", date(2030, 5, 17))
        )
        modified_problem = LabProblem(
            "lab2-p3", "Problema modificata", date(2031, 6, 18)
        )

        self.test_repo.repo_modify_lab_problem("lab1-p1", modified_problem)
        loaded_repo = LabProblemsFileRepo(str(self.file_path))

        self.assertEqual(len(loaded_repo.lab_problems), 1)
        self.assertEqual(loaded_repo.lab_problems[0].lab_num_problem_num, "lab2-p3")
        self.assertEqual(loaded_repo.lab_problems[0].description, "Problema modificata")
        self.assertEqual(loaded_repo.lab_problems[0].deadline, date(2031, 6, 18))

        with self.assertRaises(ValueError):
            self.test_repo.repo_modify_lab_problem("lab9-p9", modified_problem)

    def test_search_lab_problem(self):
        """
        Functie care testeaza search lab problem
        :return: None
        """
        problem = LabProblem("lab1-p1", "Prima problema", date(2030, 5, 17))
        self.test_repo.repo_add_lab_problem(problem)

        found_problem = self.test_repo.repo_search_lab_problem("lab1-p1")

        self.assertEqual(found_problem.lab_num_problem_num, "lab1-p1")
        self.assertEqual(found_problem.description, "Prima problema")

        with self.assertRaises(ValueError):
            self.test_repo.repo_search_lab_problem("lab9-p9")

    def test_save_data_to_file(self):
        """
        Functie care testeaza save data to file
        :return: None
        """
        memory_repo = LabProblemRepository([
            LabProblem("lab1-p1", "Prima problema", date(2030, 5, 17)),
            LabProblem("lab2-p3", "A doua problema", date(2031, 6, 18)),
        ])

        self.test_repo.repo_save_data_to_file(memory_repo.lab_problems)
        loaded_repo = LabProblemsFileRepo(str(self.file_path))

        expected = [
            (p.lab_num_problem_num, p.description, p.deadline)
            for p in memory_repo.lab_problems
        ]
        actual = [
            (p.lab_num_problem_num, p.description, p.deadline)
            for p in loaded_repo.lab_problems
        ]
        self.assertEqual(actual, expected)
