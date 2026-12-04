from FileRepository.grades_file_repo import GradesFileRepo
from FileRepository.lab_problems_file_repo import LabProblemsFileRepo
from Repository.grades_list import GradeRepository
from Repository.lab_problem_list import LabProblemRepository
from Repository.students_list import StudentsRepository
from FileRepository.students_file_repo import StudentsFileRepo
from UI.ui import UI

STORAGE_MODE = "file" # "file" "memory"

def main():
    """
    Functie care porneste aplicatia
    :return: None
    """
    if STORAGE_MODE == "memory":
        repo = StudentsRepository([])
        lab_repo = LabProblemRepository([])
        grades_repo = GradeRepository([])
    else:
        repo = StudentsFileRepo("students.csv")
        lab_repo = LabProblemsFileRepo("lab_problems.csv")
        grades_repo = GradesFileRepo("grades.csv")

    while True:
        UI().ui_menu()
        command = UI().ui_get_command()
        if command == "exit":
            exit()
        UI().ui_run_console(command, repo, lab_repo, grades_repo)

if __name__ == "__main__":
    main()
