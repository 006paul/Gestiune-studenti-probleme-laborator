from Repository.grades_list import GradeRepository
from Repository.lab_problem_list import LabProblemRepository
from Repository.students_list import StudentsRepository
from UI.ui import UI


def main():
    """
    Functie care porneste aplicatia
    :return: None
    """
    repo = StudentsRepository([])
    lab_repo = LabProblemRepository([])
    grades_repo = GradeRepository([])

    while True:
        UI().ui_menu()
        command = UI().ui_get_command()
        if command == "exit":
            exit()
        UI().ui_run_console(command, repo, lab_repo, grades_repo)

if __name__ == "__main__":
    main()
