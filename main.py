from src.fileworker import JsonFileWorker
from src.hh_api import HeadHunterApi
from src.user_interface import (comparative_manager, delete_manager, get_file_name, get_key_word, get_list_for_delete,
                                get_top_n_vacancy, get_user_page, get_user_query, get_user_salary, main_menu)
from src.vacancy_adapter import VacancyAdapter


def main() -> None:
    """Главная функция связывающая всю логику"""
    print("Добро пожаловать!")
    file_name = get_file_name()  # пользователь может присвоить имя файлу с вакансиями
    fileworker = JsonFileWorker(file_name)  # вызываем fileworker

    while True:

        user_answer = main_menu()  # запускаем главное меню
        if user_answer == 1:  # если 1 делаем запрос к апи

            user_query = get_user_query()  # получаем поисковый запрос от пользователя
            user_page = get_user_page()  # получаем кол-во страниц для запроса
            class_hh_api = HeadHunterApi()  # вызываем класс для работы с апи
            data_raw = class_hh_api.get_response(user_query, user_page)  # сохраняем массив данных

            adapter = VacancyAdapter()  # вызываем класс адаптер для подготовки вакансий

            list_of_vacancy = adapter.enumeration_vacancy(data_raw)  # сохраняем в переменную список вакансий

            # запускаем цикл, с добавлением вакансий в файл
            for vacancy in list_of_vacancy:
                fileworker.add_vacancy(vacancy)

        elif user_answer == 2:
            user_keyword = get_key_word()  # ключевое слово для выбора вакансий
            user_salary = get_user_salary()  # запрашивает минимальную зарплату
            user_top_n = get_top_n_vacancy()  # запрашивает количество вакансий для топа

            data = fileworker.get_vacancy(keyword=user_keyword, min_salary=user_salary, top_n=user_top_n)
            print(data)

        elif user_answer == 3:
            print("Чтобы подобрать список вакансий для удаления нужно ключевое слово")
            user_keyword = get_key_word()  # ключевое слово для выбора вакансий на удаление

            # помещаем в переменную вакансии по ключевому слову
            list_vacancies = fileworker.get_vacancy(keyword=user_keyword)
            # получаем список словарей с id для удобства удаления
            list_with_dicts = get_list_for_delete(list_vacancies)
            # менеджер получает список для удаления и fileworker
            delete_manager(list_with_dicts, fileworker)

        elif user_answer == 4:
            # ключевое слово для выбора вакансий
            user_keyword = get_key_word()
            # получаем список вакансий по ключевому слову
            list_vacancies = fileworker.get_vacancy(keyword=user_keyword)
            # вызываем менеджер сравнения
            comparative_manager(list_vacancies)

        elif user_answer == 0:
            print("Работа завершена")
            break

        else:
            print("Ошибка. Выберите вариант из предложенных в меню")


if __name__ == "__main__":
    main()
