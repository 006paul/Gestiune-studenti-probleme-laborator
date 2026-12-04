import unittest
import tempfile
from pathlib import Path

from Domain.student import Student
from FileRepository.students_file_repo import StudentsFileRepo
from Repository.students_list import StudentsRepository


class StudentsFileTests(unittest.TestCase):
    def setUp(self):
        """
        Functie care pregateste datele pentru test
        :return: None
        """
        self.test_dir = tempfile.TemporaryDirectory()
        self.file_path = Path(self.test_dir.name) / "students.csv_test"
        self.test_repo = StudentsFileRepo(str(self.file_path))

    def tearDown(self):
        """
        Functie care sterge datele temporare de test
        :return: None
        """
        self.test_dir.cleanup()

    def test_add_student(self):
        """
        Functie care testeaza add student
        :return: None
        """
        self.test_repo.repo_add_student(Student(1, "Paul", 216))

        loaded_repo = StudentsFileRepo(str(self.file_path))

        self.assertEqual(len(loaded_repo.students), 1)
        self.assertEqual(loaded_repo.students[0].name, "Paul")
        self.assertEqual(loaded_repo.students[0].group, 216)
        self.assertEqual(loaded_repo.students[0].id_student, 1)

    def test_remove_student(self):
        """
        Functie care testeaza remove student
        :return: None
        """
        self.test_repo.repo_add_student(Student(1, "Paul", 216))
        self.test_repo.repo_add_student(Student(2, "Andrei", 216))
        self.test_repo.repo_remove_student(1)

        loaded_repo = StudentsFileRepo(str(self.file_path))

        self.assertEqual(len(loaded_repo.students), 1)
        self.assertEqual(loaded_repo.students[0].name, "Andrei")

    def test_modify_student(self):
        """
        Functie care testeaza modify student
        :return: None
        """
        self.test_repo.repo_add_student(Student(1, "Paul", 216))
        self.test_repo.repo_add_student(Student(2, "Andrei", 216))
        student = Student(1, "Marius", 200)
        self.test_repo.repo_modify_students(student)

        loaded_repo = StudentsFileRepo(str(self.file_path))
        self.assertEqual(len(loaded_repo.students), 2)
        self.assertEqual(loaded_repo.students[0].name, "Marius")
        self.assertEqual(loaded_repo.students[0].id_student, 1)
        self.assertEqual(loaded_repo.students[0].group, 200)

    def test_search_students(self):
        """
        Functie care testeaza search students
        :return: None
        """
        self.test_repo.repo_add_student(Student(1, "Paul", 216))
        self.test_repo.repo_add_student(Student(2, "Andrei", 216))
        searched_student = self.test_repo.repo_search_students(1)
        self.assertEqual(searched_student, self.test_repo.students[0])

    def test_save_data_to_file(self):
        """
        Functie care testeaza save data to file
        :return: None
        """
        memory_repo = StudentsRepository([Student(1, "Paul", 216),
                                          Student(2, "Andrei", 216)])
        StudentsFileRepo(str(self.file_path)).repo_save_data_to_file(memory_repo.students)
        loaded_repo = StudentsFileRepo(str(self.file_path))
        self.assertEqual(len(loaded_repo.students), len(memory_repo.students))




