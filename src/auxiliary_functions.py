from typing import List

from src.vacancy import Vacancy


def get_highest_salary(vacancies: List[Vacancy]) -> Vacancy | None:
    if not vacancies:
        return None
    return max(vacancies)


def get_lowest_salary(vacancies: List[Vacancy]) -> Vacancy | None:
    if not vacancies:
        return None
    return min(vacancies)


def sort_by_salary_desc(vacancies: List[Vacancy]) -> List[Vacancy]:
    return sorted(vacancies, reverse=True)


def sort_by_salary_asc(vacancies: List[Vacancy]) -> List[Vacancy]:
    return sorted(vacancies)
