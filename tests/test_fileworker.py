import json
import os
from unittest.mock import patch

from src.fileworker import JsonFileWorker
from src.vacancy import Vacancy


def test_save_and_load(worker):
    test_data = {"name": "test", "requirement": "req"}
    worker._save(test_data)
    data = worker._load()
    assert data == test_data


def test_load_when_file_not_exists():
    """Альтернативный подход"""
    worker = JsonFileWorker("test.json")

    with patch('os.path.exists') as mock_exists:
        mock_exists.return_value = False
        result = worker._load()

        assert result == []
        mock_exists.assert_called_once_with(worker.filepath)


def test_load_decode_error():
    worker = JsonFileWorker("test.json")

    with patch('os.path.exists', return_value=True):
        with patch('builtins.open'):
            with patch('json.load', side_effect=json.JSONDecodeError("broken", "text", 0)):
                assert worker._load() == []


def test_vacancy_to_dict(worker):
    vacancy = Vacancy("name", "http//url", 100, "req")
    vacancy_dict = {
        "name": "name",
        "url": "http//url",
        "salary": 100,
        "requirement": "req"
    }
    data = worker._vacancy_to_dict(vacancy)
    assert data == vacancy_dict


def test_add_vacancy(worker):
    v = Vacancy("Python Dev", "http://1", 100, "req")

    result = worker.add_vacancy(v)

    assert result is True
    assert len(worker._load()) == 1


def test_get_by_keyword(worker):
    worker.add_vacancy(Vacancy("Python Dev", "http://1", 100, "backend"))
    worker.add_vacancy(Vacancy("Java Dev", "http://2", 200, "spring"))

    result = worker.get_vacancy(keyword="python")

    assert len(result) == 1
    assert result[0]["name"] == "Python Dev"


def test_delete_existing(worker):
    worker.add_vacancy(Vacancy("Python", "http/url1", 100, ""))

    deleted = worker.delete_vacancy("http/url1")

    assert deleted is True
    assert worker._load() == []


def test_file_created(tmp_path, monkeypatch):
    monkeypatch.setattr("src.fileworker.os.path.dirname", lambda _: str(tmp_path))
    worker = JsonFileWorker("test.json")

    assert os.path.exists(worker.filepath)


def test_get_by_salary(worker):
    worker.add_vacancy(Vacancy("A", "http/1", 100, ""))
    worker.add_vacancy(Vacancy("B", "http/2", 200, ""))

    result = worker.get_vacancy(min_salary=150)

    assert len(result) == 1
    assert result[0]["salary"] == 200


def test_get_top_n(worker):
    for i in range(5):
        worker.add_vacancy(Vacancy(f"A{i}", f"http/url{i}", i * 100, ""))

    result = worker.get_vacancy(top_n=2)

    assert len(result) == 2
