from abc import ABC, abstractmethod

import json
import os


class AbstractFileWorker(ABC):
    """Абстрактный метод для работы с файлами"""
    pass

    @abstractmethod
    def save_vacancy(self, data):
        pass

    @abstractmethod
    def delete_vacancy(self):
        pass

    @abstractmethod
    def get_vacancy(self, criteria):
        pass

class JsonFileWorker:
    """
    Класс работает с данными. Принимает имя файла из папки дата.
    Если файла не существует, он будет создан. Имя файла по умолчанию vacancies.
    """

    def __init__(self, filename='vacancies.json'):
        self.filename = filename
        current_dir = os.path.dirname(__file__)
        project_root = os.path.dirname(current_dir)
        self.filepath = os.path.join(project_root, 'data', filename)

    def save(self, data):
        """Сохраняет данные в json-файл"""
        with open(self.filepath, 'w', encoding='utf-8') as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
