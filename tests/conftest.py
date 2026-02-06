import pytest
from src.fileworker import JsonFileWorker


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
