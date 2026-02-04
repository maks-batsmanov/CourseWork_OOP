from unittest.mock import Mock, patch

import requests.exceptions

from src.hh_api import HeadHunterApi


def test_get_vacancies_success():
    api = HeadHunterApi()

    fake_response = Mock()
    fake_response.status_code = 200
    fake_response.json.return_value = {"items": [{"name": "Python dev", "alternate_url": "http://test"}]}

    with patch("requests.get", return_value=fake_response):
        result = api.get_vacancies("python", 1)
        print(result)

    assert len(result) == 1


def test_get_vacancies_error():
    api = HeadHunterApi()

    fake_response = Mock()
    fake_response.status_code = 500

    with patch("requests.get", return_value=fake_response):
        result = api.get_vacancies("python", 1)

    assert result is False


def test_get_vacancies_returns_empty_list_when_connect_fails():
    """Тест возвращает пустой список когда API недоступно"""
    api = HeadHunterApi()
    # Мокаем _connect, чтобы возвращал False
    with patch.object(api, "_connect", return_value=False):
        # Также мокаем _get_response, чтобы он не вызывался
        with patch.object(api, "_get_response") as mock_get_response:
            result = api._get_vacancies("python", 3)

            # Проверяем, что вернулся пустой список
            assert result == []
            # Проверяем, что _get_response не вызывался
            mock_get_response.assert_not_called()


def test_connect_handles_connection_error():
    """Метод _connect обрабатывает ConnectionError и возвращает False"""
    api = HeadHunterApi()

    # Мокаем requests.get, чтобы выбрасывал ConnectionError
    with patch("src.hh_api.requests.get") as mock_get:
        mock_get.side_effect = requests.exceptions.ConnectionError("Нет соединения")
        # Проверяем, что возвращается False (а не выбрасывается исключение)
        result = api._connect()
        assert result is False
