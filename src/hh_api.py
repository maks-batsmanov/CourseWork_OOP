from abc import ABC, abstractmethod

import requests
from requests import Response

from src.fileworker import JsonFileWorker


class AbstractAPI(ABC):
    """Абстрактный класс для работы с API сервисов вакансий"""
    def __init__(self):
        pass

    @abstractmethod
    def _connect(self):
        pass

    def get_response(self, keyword, user_page):
        return self._get_response(keyword, user_page)

    @abstractmethod
    def _get_response(self, keyword, user_page):
        pass

    def get_vacancies(self, keyword, user_page):
        return self._get_vacancies(keyword, user_page)

    @abstractmethod
    def _get_vacancies(self, keyword, user_page):
        pass


class HeadHunterApi(AbstractAPI):
    """Класс для работы с API HeadHunter"""

    def __init__(self):
        self.__url = 'https://api.hh.ru/vacancies'
        self.__headers = {'User-Agent': 'HH-User-Agent'}
        self.__params = {'text': '', 'page': 0, 'per_page': 100}
        self.__vacancies = []
        super().__init__()

    def _connect(self):
        """Метод проверяет, что API отвечает"""
        try:
            test_params = self.__params.copy()  # копируем параметры для теста
            test_params['text'] = ''  # меняем текст на пустое поле
            response = requests.get(self.__url, headers=self.__headers, params=test_params)  # делаем запрос
            if response.status_code == 200:  # если статус 200 возвращаем True
                return True
            else:
                return False  # в другом случае False
        except requests.exceptions.RequestException:  # если в блоке происходит ошибка выбрасываем исключение
            print('Ошибка подключения')
            return False

    def _get_response(self, keyword: str, user_page: int) -> Response:
        """Метод делает запрос к API"""
        self.__params['text'] = keyword  # принимаем ключевое слово
        self.__params['page'] = user_page  # задаем кол-во страниц
        response = requests.get(self.__url, headers=self.__headers, params=self.__params)  # делаем запрос
        if response.status_code != 200:  # если статус не 200 выбрасываем исключение
            raise requests.exceptions.HTTPError(
                f"API вернул статус {response.status_code}: {response.reason}"
            )
        else:
            return response  # возвращаем response

    def _get_vacancies(self, keyword: str, user_page: int) -> list:
        """
        Метод управляет кол-вом запросов к API.
        Получает вакансии
        """
        page = 0  # задаем значение страницы 0
        self.__vacancies.clear()  # очищаем список вакансий
        if self._connect():  # проверяем соединение
            while page < user_page:  # начинаем цикл пока не дойдем до страницы заданной пользователем
                response = self._get_response(keyword, page)  # делаем запрос
                vacancies = response.json()['items']  # записываем в переменную вакансии по ключу items
                page += 1  # добавляем одну страницу
                self.__vacancies.extend(vacancies)  # добавляет новые вакансии в список с вакансиями
            return self.__vacancies  # возвращаем список с вакансиями
        else:
            return []  # возвращаем пустой список, если api недоступен


if __name__ == '__main__':

    file_worker = JsonFileWorker()

    hh = HeadHunterApi(file_worker)

    res = hh.get_vacancies('пайтон')

    hh.file_worker.save(res)
