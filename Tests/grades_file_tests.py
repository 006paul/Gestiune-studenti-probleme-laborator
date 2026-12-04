import tempfile
import unittest
from datetime import date
from pathlib import Path

from Domain.gradedto import GradeDTO
from Domain.lab_problem import LabProblem
from Domain.student import Student
from FileRepository.grades_file_repo import GradesFileRepo
from Repository.grades_list import GradeRepository


class GradesFileTests(unittest.TestCase):
    def setUp(self):
        """
        Functie care pregateste datele pentru test
        :return: None
        """
        self.test_dir = tempfile.TemporaryDirectory()
        self.file_path = Path(self.test_dir.name) / "grades_test.csv"
        self.test_repo = GradesFileRepo(str(self.file_path))
        self.student = Student(1, "Paul", 216)
        self.problem1 = LabProblem("lab1-p1", "Prima problema", date(2030, 5, 17))
        self.problem2 = LabProblem("lab1-p2", "A doua problema", date(2030, 5, 18))

    def tearDown(self):
        """
        Functie care sterge datele temporare de test
        :return: None
        """
        self.test_dir.cleanup()

    def test_load_empty_file_repository(self):
        """
        Functie care testeaza load empty file repository
        :return: None
        """
        self.assertEqual(self.test_repo.grades, [])

    def test_assign_problem_persists_to_file(self):
        """
        Functie care testeaza assign problem persists to file
        :return: None
        """
        self.test_repo.repo_assign_problem(self.student, self.problem1)

        loaded_repo = GradesFileRepo(str(self.file_path))

        self.assertEqual(len(loaded_repo.grades), 1)
        self.assertEqual(loaded_repo.grades[0].student_id, 1)
        self.assertEqual(loaded_repo.grades[0].lab_problem_num, "lab1-p1")
        self.assertIsNone(loaded_repo.grades[0].grade)

        with self.assertRaises(ValueError):
            self.test_repo.repo_assign_problem(self.student, self.problem1)

    def test_grade_assigned_problem_persists_to_file(self):
        """
        Functie care testeaza grade assigned problem persists to file
        :return: None
        """
        self.test_repo.repo_assign_problem(self.student, self.problem1)
        self.test_repo.repo_grade_assigned_problem(self.student, self.problem1, 9.5)

        loaded_repo = GradesFileRepo(str(self.file_path))

        self.assertEqual(loaded_repo.grades[0].grade, 9.5)

    def test_grade_unassigned_problem_raises(self):
        """
        Functie care testeaza grade unassigned problem raises
        :return: None
        """
        with self.assertRaises(ValueError):
            self.test_repo.repo_grade_assigned_problem(self.student, self.problem1, 9)

    def test_remove_grade_persists_to_file(self):
        """
        Functie care testeaza remove grade persists to file
        :return: None
        """
        self.test_repo.repo_assign_problem(self.student, self.problem1)
        self.test_repo.repo_assign_problem(self.student, self.problem2)

        self.test_repo.repo_remove_grade(1, "lab1-p1")
        loaded_repo = GradesFileRepo(str(self.file_path))

        self.assertEqual(len(loaded_repo.grades), 1)
        self.assertEqual(loaded_repo.grades[0].lab_problem_num, "lab1-p2")

        with self.assertRaises(ValueError):
            self.test_repo.repo_remove_grade(1, "lab9-p9")

    def test_remove_student_grades_persists_to_file(self):
        """
        Functie care testeaza remove student grades persists to file
        :return: None
        """
        self.test_repo.repo_assign_problem(self.student, self.problem1)
        self.test_repo.repo_assign_problem(Student(2, "Andrei", 216), self.problem2)

        self.test_repo.repo_remove_student_grades(1)
        loaded_repo = GradesFileRepo(str(self.file_path))

        self.assertEqual(len(loaded_repo.grades), 1)
        self.assertEqual(loaded_repo.grades[0].student_id, 2)

    def test_remove_lab_problem_grades_persists_to_file(self):
        """
        Functie care testeaza remove lab problem grades persists to file
        :return: None
        """
        self.test_repo.repo_assign_problem(self.student, self.problem1)
        self.test_repo.repo_assign_problem(Student(2, "Andrei", 216), self.problem2)

        self.test_repo.repo_remove_lab_problem_grades("lab1-p1")
        loaded_repo = GradesFileRepo(str(self.file_path))

        self.assertEqual(len(loaded_repo.grades), 1)
        self.assertEqual(loaded_repo.grades[0].lab_problem_num, "lab1-p2")

    def test_rename_problem_grades_persists_to_file(self):
        """
        Functie care testeaza rename problem grades persists to file
        :return: None
        """
        self.test_repo.repo_assign_problem(self.student, self.problem1)

        self.test_repo.repo_rename_problem_grades("lab1-p1", "lab2-p4")
        loaded_repo = GradesFileRepo(str(self.file_path))

        self.assertEqual(loaded_repo.grades[0].lab_problem_num, "lab2-p4")

    def test_search_grade(self):
        """
        Functie care testeaza search grade
        :return: None
        """
        self.test_repo.repo_assign_problem(self.student, self.problem1)

        found_grade = self.test_repo.repo_search_grade(1, "lab1-p1")

        self.assertEqual(found_grade.student_id, 1)
        self.assertIsNone(self.test_repo.repo_search_grade(1, "lab9-p9"))

    def test_save_data_to_file(self):
        """
        Functie care testeaza save data to file
        :return: None
        """
        memory_repo = GradeRepository([
            GradeDTO(1, "lab1-p1", 9.5),
            GradeDTO(2, "lab1-p2", None),
        ])

        self.test_repo.repo_save_data_to_file(memory_repo.grades)
        loaded_repo = GradesFileRepo(str(self.file_path))

        expected = [
            (g.student_id, g.lab_problem_num, g.grade)
            for g in memory_repo.grades
        ]
        actual = [
            (g.student_id, g.lab_problem_num, g.grade)
            for g in loaded_repo.grades
        ]
        self.assertEqual(actual, expected)
