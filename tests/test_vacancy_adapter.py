from unittest.mock import patch

from src.vacancy import Vacancy
from src.vacancy_adapter import VacancyAdapter


def test_enumeration_vacancy_and_create_from_dict(raw_vacancies):
    adapter = VacancyAdapter()
    result = adapter.enumeration_vacancy(raw_vacancies)

    assert isinstance(result, list)
    assert len(result) == 2
    assert all(isinstance(v, Vacancy) for v in result)

    assert result[0].name == "developer"
    assert result[0].salary == 100000
    assert result[0].requirement == "django"

    assert result[1].name == "developer"
    assert result[1].salary == 120000
    assert result[1].requirement == "flask"


def test_create_from_dict(raw_vacancy):
    adapter = VacancyAdapter()
    result = adapter.create_from_dict(raw_vacancy)

    assert isinstance(result, Vacancy)
    assert result.name == "developer"
    assert result.salary == 150000
    assert result.requirement == "django, flask"


def test_create_from_dict_salary_requirement_none():
    adapter = VacancyAdapter()
    test_data = {"name": "develop", "alternate_url": "http//headhunter.ru"}
    result = adapter.create_from_dict(test_data)

    assert isinstance(result, Vacancy)
    assert result.name == "develop"
    assert result.salary == 0
    assert result.requirement == ""


@patch.object(VacancyAdapter, "create_from_dict")
def test_enumeration_vacancy(mock_func, raw_vacancy):
    v1 = Vacancy("developer", "http//headhunter//1.ru", 150000, "django, flask")
    v2 = Vacancy("develop", "http//headhunter//2.ru", 90000, "")
    v3 = None
    mock_func.side_effect = [v1, v2, v3]

    adapter = VacancyAdapter()
    result = adapter.enumeration_vacancy([{}, {}, {}])

    assert result[0].name == "developer"
    assert result[0].salary == 150000
    assert result[0].requirement == "django, flask"

    assert result[1].name == "develop"
    assert result[1].salary == 90000
    assert result[1].requirement == ""

    assert len(result) == 2
