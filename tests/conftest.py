import pytest
from src.fileworker import JsonFileWorker
from src.vacancy import Vacancy


@pytest.fixture
def raw_vacancies():
    return [
        {
            "name": "developer",
            "alternate_url": "http//headhunter/123.ru",
            "salary": {
                "from": 100000
            },
            "snippet": {
                "requirement": "django"
            }
         },
        {
            "name": "developer",
            "alternate_url": "http//headhunter/789.ru",
            "salary": {
                "from": 120000
            },
            "snippet": {
                "requirement": "flask"
            }
        }
    ]

@pytest.fixture
def raw_vacancy():
    return {
            "name": "developer",
            "alternate_url": "http//headhunter.ru",
            "salary": {
                "from": 150000
            },
            "snippet": {
                "requirement": "django, flask"
            }
        }

@pytest.fixture
def raw_vacancy_error():
    return {
            "name": "develop",
            "alternate_url": "http//headhunter.ru",
        }

@pytest.fixture
def worker(tmp_path, monkeypatch):
    monkeypatch.setattr("src.fileworker.os.path.dirname", lambda _: str(tmp_path))
    return JsonFileWorker("test.json")

@pytest.fixture
def vacancies():
    v1 = Vacancy("name_1", "http//1", 1000, "req_1")
    v2 = Vacancy("name_2", "http//2", 2000, "req_2")
    return [v1, v2]










