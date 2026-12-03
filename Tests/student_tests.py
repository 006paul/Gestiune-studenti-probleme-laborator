import unittest
from Business.student_services import StudentsService
from Domain.gradedto import GradeDTO
from Domain.student import Student
from Repository.grades_list import GradeRepository
from Repository.students_list import StudentsRepository
from Validations.student_validations import StudentValidations


class StudentsTests(unittest.TestCase):
    def test_students(self):
        """
        Functie care testeaza clasa Student
        :return: None
        """
        student = Student(1, "Paul Andrei", 216)
        self.assertEqual(student.id_student, 1)
        self.assertEqual(student.name, "Paul Andrei")
        self.assertEqual(student.group, 216)

    def test_students_getters_and_setters(self):
        """
        Functie care testeaza getters pentru id_student, name, group
        :return: None
        """
        student = Student(1, "Paul Andrei", 216)
        student.name = "Paul"
        self.assertEqual(student.name, "Paul")
        student.group = 2
        self.assertEqual(student.group, 2)

        with self.assertRaises(ValueError):
            student.group = -1
        with self.assertRaises(ValueError):
            student.name = ""
        with self.assertRaises(ValueError):
            student.name = "      "
        with self.assertRaises(ValueError):
            student.name = None
        with self.assertRaises(ValueError):
            student.name = "123"

    def test_students_repo(self):
        """
        Functie care testeaza clasa StudentsRepository
        :return: None
        """
        test_repo = StudentsRepository([Student(1, "Paul Andrei", 216),
                                        Student(2, "Marius", 214),
                                        Student(3, "David", 214)])
        self.assertEqual(len(test_repo.students), 3)
        self.assertEqual(test_repo.students[0].id_student, 1)
        self.assertEqual(test_repo.students[0].name, "Paul Andrei")
        self.assertEqual(test_repo.students[0].group, 216)

    def test_students_repo_add_student(self):
        """
        Functie care testeaza repo_add_student
        :return: None
        """
        test_repo = StudentsRepository([Student(1, "Paul Andrei", 216),
                                        Student(2, "Marius", 214),
                                        Student(3, "David", 214)])
        student = Student(4, "Ion", 211)
        test_repo.repo_add_student(student)
        self.assertEqual(len(test_repo.students), 4)

        invalid_student = Student(2, "Paul Andrei", 216)
        with self.assertRaises(ValueError):
            test_repo.repo_add_student(invalid_student)

    def test_students_repo_remove_student(self):
        """
        Functie care testeaza repo_remove_student
        :return: None
        """
        test_repo = StudentsRepository([Student(1, "Paul Andrei", 216),
                                        Student(2, "Marius", 214),
                                        Student(3, "David", 214)])
        test_repo.repo_remove_student(3)
        self.assertEqual(len(test_repo.students), 2)

        with self.assertRaises(ValueError):
            test_repo.repo_remove_student(4)

    def test_add_student(self):
        """
        Functie care testeaza add_student
        :return: None
        """
        test_repo = StudentsRepository([Student(1, "Paul Andrei", 216),
                                        Student(2, "Marius", 214),
                                        Student(3, "David", 214)])
        StudentsService().add_student(test_repo, 4, "Ion", 221)
        self.assertEqual(len(test_repo.students), 4)

        with self.assertRaises(ValueError):
            StudentsService().add_student(test_repo, 4, "Ion", 221)
        with self.assertRaises(ValueError):
            StudentsService().add_student(test_repo, -1, "Ion", 221)
        with self.assertRaises(ValueError):
            StudentsService().add_student(test_repo, 5, "    ", 221)
        with self.assertRaises(ValueError):
            StudentsService().add_student(test_repo, 6, "Ion", -5)

    def test_add_student_black_box(self):
        """
        Functie care face black-box testing pentru add_student
        :return: None
        """
        repo = StudentsRepository([])
        service = StudentsService()

        service.add_student(repo, 1, "Andrei", 216)

        self.assertEqual(len(repo.students), 1)
        self.assertEqual(repo.students[0].name, "Andrei")

        with self.assertRaises(ValueError):
            service.add_student(repo, 2, "", 216)

        self.assertEqual(len(repo.students), 1)

    def test_remove_student(self):
        """
        Functie care testeaza remove_student
        :return: None
        """
        test_repo = StudentsRepository([Student(1, "Paul Andrei", 216),
                                        Student(2, "Marius", 214),
                                        Student(3, "David", 214)])
        test_grades_repo = GradeRepository([
            GradeDTO(1, "lab1-p1", 9.5),
            GradeDTO(2, "lab1-p1", 8.0)])
        StudentsService().remove_student(test_repo, test_grades_repo, 2)
        self.assertEqual(len(test_repo.students), 2)
        self.assertEqual(len(test_grades_repo.grades), 1)

        with self.assertRaises(ValueError):
            StudentsService().remove_student(test_repo, test_grades_repo, 2)

    def test_validate_student(self):
        """
        Functie care testeaza validate_student
        :return: None
        """
        student1 = Student(-1, "Paul Andrei1", -216)
        with self.assertRaises(ValueError):
            StudentValidations().validate_student(student1)

        student2 = Student(1, "       ", 216)
        with self.assertRaises(ValueError):
            StudentValidations().validate_student(student2)

        student3 = Student(1, "Paul Andrei", 216)
        self.assertEqual(StudentValidations().validate_student(student3), None)

    def test_modify_student(self):
        """
        Functie care testeaza modify_student
        :return: None
        """
        test_repo = StudentsRepository([Student(1, "Paul Andrei", 216),
                                        Student(2, "Marius", 214),
                                        Student(3, "David", 214)])
        StudentsService().modify_student(test_repo, 3, "Ion", 221)
        self.assertEqual(test_repo.students[2].name, "Ion")
        self.assertEqual(test_repo.students[2].group, 221)

        with self.assertRaises(ValueError):
            StudentsService().modify_student(test_repo, 4, "Ion", 221)

    def test_repo_modify_student(self):
        """
        Functie care testeaza repo_modify_student
        :return: None
        """
        test_repo = StudentsRepository([Student(1, "Paul Andrei", 216),
                                        Student(2, "Marius", 214),
                                        Student(3, "David", 214)])
        student = Student(3, "Ion", 221)
        test_repo.repo_modify_students(student)
        self.assertEqual(test_repo.students[2].name, "Ion")
        self.assertEqual(test_repo.students[2].group, 221)

        invalid_student = Student(10, "Paul", 21)
        with self.assertRaises(ValueError):
            test_repo.repo_modify_students(invalid_student)

    def test_repo_search_students(self):
        """
        Functie care testeaza repo_search_students
        :return: None
        """
        test_repo = StudentsRepository([Student(1, "Paul Andrei", 216),])
        searched_student = test_repo.repo_search_students(1)
        self.assertEqual(test_repo.students[0], searched_student)


    def test_search_students(self):
        """
        Functie care testeaza search_students
        :return: None
        """
        test_repo = StudentsRepository([Student(1, "Paul Andrei", 216), ])
        searched_student = StudentsService().search_students(test_repo, 1)
        self.assertEqual(test_repo.students[0], searched_student)

        with self.assertRaises(ValueError):
            StudentsService().search_students(test_repo, 2)

    def test_add_random_students(self):
        """
        Functie care testeaza add_random_students
        :return: None
        """
        test_repo = StudentsRepository([])

        with self.assertRaises(ValueError):
            StudentsService().add_random_students(test_repo, -1)
        with self.assertRaises(ValueError):
            StudentsService().add_random_students(test_repo, "abc")

        StudentsService().add_random_students(test_repo, 10)
        self.assertEqual(len(test_repo.students), 10)

    def test_str(self):
        """
        Functie care testeaza str
        :return: None
        """
        student = Student(1, "Paul Andrei", 216)

        self.assertEqual(str(student),"ID: 1 | Nume: Paul Andrei | Grupa: 216")


