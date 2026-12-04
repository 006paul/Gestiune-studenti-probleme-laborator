from datetime import date, datetime

from Domain.lab_problem import LabProblem


class LabProblemsFileRepo:
    def __init__(self, file_path):
        """
        Constructorul clasei LabProblemsFileRepo
        :param file_path: calea fisierului
        :return: None
        """
        self.__file_path = file_path
        self.__lab_problems = self.load_file()

    def load_file(self):
        """
        Functie care citeste problemele de laborator din fisier.
        :return: lista incarcata din fisier
        """
        lab_problems = []
        try:
            with open(self.__file_path) as file:
                for line in file:
                    if line.strip():
                        lab_problem_num, description, deadline_txt = line.strip().split(',')
                        deadline = datetime.strptime(deadline_txt, "%d/%m/%Y").date()
                        lab_problems.append(LabProblem(lab_problem_num, description, deadline))

        except FileNotFoundError:
            return []

        return lab_problems

    def save_to_file(self):
        """
        Functie care rescrie fisierul cu problemele curente.
        :return: None
        """
        with open(self.__file_path, 'w') as file:
            for problem in self.__lab_problems:
                file.write(f"{problem.lab_num_problem_num},{problem.description},{problem.deadline.strftime("%d/%m/%Y")}\n")

    def append_to_file(self, problem):
        """
        Functie care adauga o problema la sfarsitul fisierului.
        :param problem: problema de laborator
        :return: None
        """
        with open(self.__file_path, 'a') as file:
            file.write(f"{problem.lab_num_problem_num},{problem.description},{problem.deadline.strftime("%d/%m/%Y")}\n")

    def repo_add_lab_problem(self, lab_problem : LabProblem):
        """
        Functie care adauga o problema noua si o salveaza in fisier.
        :param lab_problem: problema de laborator
        :return: None
        """
        if any(p.lab_num_problem_num == lab_problem.lab_num_problem_num for p in self.__lab_problems):
            raise ValueError("Problema exista deja")
        self.__lab_problems.append(lab_problem)
        self.append_to_file(lab_problem)

    def repo_remove_lab_problem(self, lab_problem_num):
        """
        Functie care sterge problema indicata si salveaza lista actualizata.
        :param lab_problem_num: numarul problemei de laborator
        :return: None
        """
        for p in self.__lab_problems:
            if p.lab_num_problem_num == lab_problem_num:
                self.__lab_problems.remove(p)
                self.save_to_file()
                return
        raise ValueError("Problema nu exista")

    def repo_modify_lab_problem(self, lab_problem_num, lab_problem : LabProblem):
        """
        Functie care modifica problema indicata si salveaza lista actualizata.
        :param lab_problem_num: numarul problemei de laborator
        :param lab_problem: problema de laborator
        :return: None
        """
        if lab_problem.lab_num_problem_num != lab_problem_num:
            for p in self.__lab_problems:
                if p.lab_num_problem_num == lab_problem.lab_num_problem_num:
                    raise ValueError("Exista deja o problema cu acest numar")

        for p in self.__lab_problems:
            if p.lab_num_problem_num == lab_problem_num:
                p.lab_num_problem_num = lab_problem.lab_num_problem_num
                p.description = lab_problem.description
                p.deadline = lab_problem.deadline
                self.save_to_file()
                return
        raise ValueError("Problema nu exista")

    def repo_search_lab_problem(self, lab_problem_num):
        """
        Functie care cauta problema dupa numarul ei.
        :param lab_problem_num: numarul problemei de laborator
        :return: problema de laborator cautata
        """
        for p in self.__lab_problems:
            if p.lab_num_problem_num == lab_problem_num:
                return p
        raise ValueError("Problema nu exista")

    @property
    def lab_problems(self):
        """
        Getter pentru lab_problems
        :return: lista de probleme de laborator
        """
        return self.__lab_problems

    def repo_save_data_to_file(self, current_problem_list):
        """
        Functie care salveaza in fisier lista de probleme primita
        :param current_problem_list: lista curenta de probleme
        :return: None
        """
        with open(self.__file_path, 'w') as file:
            for problem in current_problem_list:
                file.write(f"{problem.lab_num_problem_num},{problem.description},{problem.deadline.strftime("%d/%m/%Y")}\n")
