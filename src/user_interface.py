import re
from src.fileworker import JsonFileWorker
from src.auxiliary_functions import get_highest_salary, get_lowest_salary, sort_by_salary_desc, sort_by_salary_asc


def main_menu() -> int:
    """Меню для пользователя"""
    print()
    print("Выберите желаемое действие:")
    print("Добавить вакансии в файл с сайта hh.ru - 1")
    print("Получить имеющиеся вакансии из файла по ключевому слову и минимальной зарплате - 2")
    print("Удалить вакансию из файла - 3")
    print("Сравнить вакансии по зарплате - 4")
    print("Закончить работу - 0")
    return int(input("Ввод: "))


def get_user_query() -> str:
    """Запрашивает поисковой запрос"""
    return input("Введите поисковой запрос: ")


def get_user_page() -> int:
    """Запрашивает количество страниц для получения от api"""
    while True:
        print()
        print("Введите количество страниц для получения от api")
        print()
        try:
            user_input = int(input("Ввод: "))
            if user_input > 0:
                return user_input
        except ValueError:
            print("Введите число!")


def get_key_word() -> str:
    """Функция получает от пользователя слово для поиска"""
    print()
    print("Введите ключевое слово для поиска вакансий")
    print()
    return input("Ввод: ")


def get_user_salary() -> int:
   """Запрашивает минимальную зарплату"""
   while True:
       print()
       print("Введите минимальную желаемую зарплату для поиска вакансий")
       print()
       try:
           user_input = int(input("Ввод: "))
           if user_input > 0:
               return user_input
       except ValueError:
           print("Введите число!")


def get_top_n_vacancy() -> int:
    """Запрашивает количество вакансий для топа"""
    while True:
        print()
        print("Введите количество вакансий")
        print()
        try:
            user_input = int(input("Ввод: "))
            if user_input > 0:
                return user_input
        except ValueError:
            print("Введите число!")


def get_file_name() -> (str | None):
    """Запрашивает имя файла"""
    print()
    print("Задать имя файла для хранения вакансий?")
    print()
    while True:
        print("Введите Да или Нет")
        user_input = input("Ввод: ").strip().lower()
        if user_input == "нет":
            print("Будет использовано имя по умолчанию vacancies.json'")
            return None
        elif user_input == "да":
            print()
            while True:
                print("Введите имя файла на английском")
                print()
                user_name = input("Ввод: ").strip()
                non_english_pattern = r'[^a-zA-Z0-9_\-\.]'  # находит НЕанглийские символы

                if re.search(non_english_pattern, user_name):
                    print("Ошибка ввода")
                    continue
                return user_name


def get_list_for_delete(vacancies: list) -> list:
    """Предоставляет удобный список вакансий для удаления"""
    result = []
    for i, vacancy in enumerate(vacancies, 1):
        new_dict = {
            "id": i,
            "name": vacancy.name,
            "url": vacancy.url,
            "salary": vacancy.salary,
            "requirement": vacancy.requirement
        }
        result.append(new_dict)

    return result


def delete_manager(list_dicts: list, fileworker: JsonFileWorker) -> None:
    """
    Помогает удалять вакансии
    """
    print(list_dicts)
    while True:
        print("Введите номер вакансии, которую нужно удалить")
        print("Чтобы прекратить удаление введите 0")
        number = int(input("Ввод: "))
        if number == 0:
            break
        else:
            url = None
            for dict_ in list_dicts:
                if dict_["id"] == number:
                    url = dict_["url"]
                    break
            if url is None:
                print(f"Вакансия с номером {number} не найдена")
                continue

            result = fileworker.delete_vacancy(url)
            if result:
                print("Вакансия успешно удалена")
            else:
                print("Не удалось удалить вакансию. Проверьте номер id")


def comparative_manager(list_vacancies: list) -> None:
    """
    Менеджер сравнения вакансий
    """

    if not list_vacancies:
        print("Список вакансий пуст")
        return

    while True:
        print("Самая высокая зарплата в категории - 1")
        print("Самая низкая зарплата в категории - 2")
        print("Сортировка вакансий по убыванию - 3")
        print("Сортировка вакансий по возрастанию - 4")
        print("Выход - 0")

        user_input = None

        try:  # ловим ошибку, если пользователь ввел не число
            user_input = int(input("Ввод: "))
        except ValueError:
            print("Введите число!")
            continue

        if user_input == 0:
            break

        elif user_input == 1:
            highest = get_highest_salary(list_vacancies)
            print(highest if highest else "Нет данных")

        elif user_input == 2:
            lowest = get_lowest_salary(list_vacancies)
            print(lowest if lowest else "Нет данных")

        elif user_input == 3:
            for vac in sort_by_salary_desc(list_vacancies):
                print(vac)

        elif user_input == 4:
            for vac in sort_by_salary_asc(list_vacancies):
                print(vac)

        else:
            print("Ошибка. Выберите вариант из предложенных в меню")


























