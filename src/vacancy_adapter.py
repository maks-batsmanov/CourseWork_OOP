from src.vacancy import Vacancy


class VacancyAdapter:
    """
    Класс адаптирует сырые вакансии от api
    в вакансию с четырьмя атрибутами класса Vacancy
    """

    @staticmethod
    def create_from_dict(raw_vacancy: dict) -> (Vacancy | None):
        """Преобразует словарь в класс vacancy"""

        salary = None  # задаем значение salary по умолчанию

        if raw_vacancy.get("salary") and raw_vacancy["salary"].get("from"):  # проверяем, что поле salary не пустое
            salary = raw_vacancy["salary"]["from"]  # задаем значение salary
        requirement = raw_vacancy.get("snippet", {}).get("requirement", "")  # безопасно получаем данные

        return Vacancy(                         # создаем объект vacancy
            name=raw_vacancy.get("name", ""),
            url=raw_vacancy.get("alternate_url", ""),
            salary=salary,
            requirement=requirement
        )

    def enumeration_vacancy(self, array_of_vacancies: list) -> list:
        """Перебирает вакансии и передает их в create_from_dict для создания объектов класса vacancy"""
        result = []

        for raw in array_of_vacancies:
            vacancy = self.create_from_dict(raw)
            if vacancy is not None:
                result.append(vacancy)
        return result


if __name__ == '__main__':
    test_vacancy = {
        "name": "Python dev",
        "alternate_url": "https://hh.ru/...",
        "salary": {"from": 100000},
        "snippet": {"requirement": "Django"}
    }
    va = VacancyAdapter
    resultt = va.create_from_dict(test_vacancy)
    print(resultt.name)
    print(resultt.url)
    print(resultt.salary)
    print(resultt.requirement)
