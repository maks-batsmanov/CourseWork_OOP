from src.auxiliary_functions import get_lowest_salary, get_highest_salary, sort_by_salary_desc, sort_by_salary_asc


def test_get_highest_salary(vacancies):
    result = get_highest_salary(vacancies)
    assert result.name == "name_2"
    assert result.url == "http//2"
    assert result.salary == 2000
    assert result.requirement == "req_2"


def test_get_highest_salary_none():
    result = get_highest_salary([])
    assert result is None


def test_get_lowest_salary(vacancies):
    result = get_lowest_salary(vacancies)
    assert result.name == "name_1"
    assert result.url == "http//1"
    assert result.salary == 1000
    assert result.requirement == "req_1"


def test_get_lowest_salary_none():
    result = get_lowest_salary([])
    assert result is None


def test_sort_by_salary_desc(vacancies):
    result = sort_by_salary_desc(vacancies)
    assert result[0].salary == 2000
    assert result[1].salary == 1000


def test_sort_by_salary_asc(vacancies):
    result = sort_by_salary_asc(vacancies)
    assert result[0].salary == 1000
    assert result[1].salary == 2000