from abc import ABC, abstractmethod

import requests

from src.fileworker import JsonFileWorker


class AbstractAPI(ABC):
    """Абстрактный класс для работы с API сервисов вакансий"""
    def __init__(self, file_worker):
        self.file_worker = file_worker

    def connect(self):
        pass

    def get_response(self, keyword, page):
        return self._get_response(keyword, page)

    @abstractmethod
    def _get_response(self, keyword, page):
        pass

    def get_vacancies(self, keyword):
        return self._get_vacancies(keyword)

    @abstractmethod
    def _get_vacancies(self, keyword):
        pass


class HeadHunterApi(AbstractAPI):
    """Класс для работы с API HeadHunter"""

    def __init__(self, file_work):
        self.__file_worker = file_work
        self.__url = 'https://api.hh.ru/vacancies'
        self.__headers = {'User-Agent': 'HH-User-Agent'}
        self.__params = {'text': '', 'page': 0, 'per_page': 100}
        self.__vacancies = []
        super().__init__(file_work)

    def _connect(self):
        """Метод проверяет, что API отвечает"""
        try:
            test_params = self.__params.copy()
            test_params['text'] = ''
            response = requests.get(self.__url, headers=self.__headers, params=test_params)
            if response.status_code == 200:
                return True
            else:
                return False
        except requests.exceptions.RequestException:
            print('Ошибка подключения')
            return False

    def _get_response(self, keyword, page):
        """Метод делает запрос к API"""
        self.__params['text'] = keyword
        self.__params['page'] = page
        response = requests.get(self.__url, headers=self.__headers, params=self.__params)
        if response.status_code != 200:
            raise requests.exceptions.HTTPError(
                f"API вернул статус {response.status_code}: {response.reason}"
            )
        else:
            return response

    def _get_vacancies(self, keyword):
        """
        Метод управляет кол-вом запросов к API.
        Получает вакансии
        """
        page = 0
        self.__vacancies.clear()
        if self._connect():
            while page < 20:
                response = self._get_response(keyword, page)
                vacancies = response.json()['items']
                page += 1
                self.__vacancies.extend(vacancies)
            return self.__vacancies
        else:
            return []


if __name__ == '__main__':

    file_worker = JsonFileWorker()

    hh = HeadHunterApi(file_worker)

    res = hh.get_vacancies('пайтон')

    hh.file_worker.save(res)
