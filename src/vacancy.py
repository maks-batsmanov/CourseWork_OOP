from typing import Union


class Vacancy:
    """Класс для работы с вакансиями"""
    __slots__ = ('name', 'url', 'salary', 'requirement')

    def __init__(self, name: str, url: str, salary: Union[int, float, None], requirement: str):

        if not isinstance(name, str) or not name.strip():  # если name не str или пустая строка
            raise ValueError('Название вакансии должно быть непустой строкой')  # выбрасывает ошибку

        if not isinstance(url, str) or not url.startswith("http"):  # если url не str или начинается не с http
            raise ValueError('Ссылка на вакансию должна быть строкой и начинаться с http')  # выбрасывает ошибку

        if salary is not None:  # если поле зарплата не пустое
            if not isinstance(salary, (int, float)):  # если зарплата не int или float
                raise TypeError('Зарплата должна быть числом или None.')  # выбрасывает ошибку
            if salary < 0:  # если зарплата отрицательное число
                raise ValueError('Зарплата не может быть отрицательным числом')  # выбрасывает ошибку

        if not isinstance(requirement, str):  # если поле requirement не str
            raise TypeError('Описание должно быть строкой')  # выбрасывает ошибку

        self.name = name
        self.url = url
        self.salary = salary if salary is not None else 0
        self.requirement = requirement

    def __eq__(self, other: Union['Vacancy', object]) -> bool:
        """Метод определяет равны ли зарплаты"""
        if not isinstance(other, Vacancy):
            return NotImplemented
        salary_self = self.salary if self.salary is not None else 0
        salary_other = other.salary if other.salary is not None else 0
        return salary_self == salary_other

    def __lt__(self, other: 'Vacancy') -> bool:
        """ Метод определяет, меньше ли зарплата текущей вакансии чем у другой"""
        if not isinstance(other, Vacancy):
            return NotImplemented
        salary_self = self.salary if self.salary is not None else 0
        salary_other = other.salary if other.salary is not None else 0
        return salary_self < salary_other

    def __gt__(self, other: 'Vacancy') -> bool:
        """Метод определяет, больше ли зарплата текущей вакансии чем у другой"""
        if not isinstance(other, Vacancy):
            return NotImplemented
        salary_self = self.salary if self.salary is not None else 0
        salary_other = other.salary if other.salary is not None else 0
        return salary_self > salary_other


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
