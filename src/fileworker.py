import json
import os
from abc import ABC, abstractmethod

from src.vacancy import Vacancy


class AbstractFileWorker(ABC):
    """Абстрактный метод для работы с файлами"""
    pass

    @abstractmethod
    def add_vacancy(self, data):
        pass

    @abstractmethod
    def get_vacancy(self, **criteria):
        pass

    @abstractmethod
    def delete_vacancy(self, **criteria):
        pass


class JsonFileWorker(AbstractFileWorker):
    """
    Класс работает с данными. Принимает имя файла из папки дата.
    Если файла не существует, он будет создан. Имя файла по умолчанию vacancies.
    """

    def __init__(self, filename='vacancies.json'):
        self._filename = filename
        current_dir = os.path.dirname(__file__)
        project_root = os.path.dirname(current_dir)
        self.filepath = os.path.join(project_root, 'data', filename)

    def _save(self, data) -> None:
        with open(self.filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def _load(self) -> list:
        """
        Проверяет, существует ли путь. Если нет - возвращает пустой список.
        Преобразует JSON в Python объект.
        """
        if not os.path.exists(self.filepath):
            return []
        with open(self.filepath, 'r', encoding='utf-8') as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []

    @staticmethod
    def _vacancy_to_dict(vacancy: Vacancy) -> dict:
        """Метод преобразует вакансию в словарь"""
        return {
            "name": vacancy.name,
            "url": vacancy.url,
            "salary": vacancy.salary,
            "requirement": vacancy.requirement
        }

    def add_vacancy(self, new_vacancy: Vacancy) -> bool:
        """Сохраняет данные в json-файл"""
        existing = self._load()  # загружаем файлы в переменную
        start_length = len(existing)  # проверяем кол-во вакансий

        existing_urls = {item.get('url') for item in existing}  # сохраняем url всех вакансий в переменную
        if new_vacancy.url not in existing_urls:  # если ссылки на новую вакансию нет списке всех вакансий:

            existing.append(self._vacancy_to_dict(new_vacancy))  # добавляем вакансию в список
            existing_urls.add(new_vacancy.url)  # добавляем ссылку в список
            self._save(existing)  # сохраняем вакансии в json
        result = start_length < len(existing)  # если список вакансий стал больше, возвращаем True
        return result

    def get_vacancy(
            self,
            keyword: str | None = None,
            min_salary: int | None = None,
            top_n: int | None = None
    ) -> list:
        """Метод принимает критерии (по умолчанию None) для поиска вакансий"""
        vacancies = self._load()
        result = []

        for vacancy in vacancies:  # записываем имя, описание и зарплату в переменные
            name = vacancy.get('name', '').lower()
            requirement = vacancy.get('requirement', '').lower()
            salary = vacancy.get('salary', 0)

            # фильтруем по ключевому слову
            if keyword:
                kw = keyword.lower()
                if kw not in name and kw not in requirement:  # проверяем, есть ли ключевое слово в имени или описании
                    continue  # если нет, отбрасываем вакансию, начинаем новую итерацию

            # фильтруем по зарплате если зарплата указана в критериях
            if min_salary is not None and min_salary > salary:  # и зарплата больше чем в вакансии
                continue  # отбрасываем вакансию, начинаем новую итерацию

            result.append(vacancy)  # подходящие вакансии добавляем в список

        # если top_n указан, берем первые top_n вакансий, перезаписываем result
        if top_n is not None:
            result = result[:top_n]

        return result

    def delete_vacancy(self, url: str) -> bool:
        """
        Метод принимает url и удаляет такую вакансию из файла.
        Возвращает True если вакансия была удалена.
        """
        vacancies = self._load()  # сохраняем вакансии в переменную

        # в result попадут только вакансии, где url не равен заданному
        result = [x for x in vacancies if x['url'] != url]
        self._save(result)

        deleted = len(vacancies) > len(result)  # проверка, если количество вакансий изменилось, вернет True
        return deleted


if __name__ == '__main__':
    vacancy1 = Vacancy(
        "Водитель",
        "https://api.hh.ru/vacancies/129224123?host=hh.ru",
        50000,
        "Стаж 20 лет"
    )
    print(f'name: {vacancy1.name}')
    print(f'vacancy: {vacancy1.url}')
    print(f'salary: {vacancy1.salary}')
    print(f'requirement: {vacancy1.requirement}')

    file_w = JsonFileWorker()
    file_w.add_vacancy(vacancy1)
    print(f'get vacancy {file_w.get_vacancy(keyword='водитель')}')
    print(f'delete vacancy {file_w.delete_vacancy('https://api.hh.ru/vacancies/129224123?host=hh.ru')}')
