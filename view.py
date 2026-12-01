class DinnerwareView:
    def show_menu(self):
        print("\n===== ОБЛІК ПОСУДУ =====")
        print("1. Додати посуд")
        print("2. Видалити посуд")
        print("3. Показати весь посуд")
        print("4. Пошук за назвою")
        print("5. Пошук за назвою та ціною")
        print("6. Підрахувати кількість")
        print("7. Зберегти у бінарний файл")
        print("8. Завантажити з бінарного файлу")
        print("9. Зберегти у JSON")
        print("10. Завантажити з JSON")
        print("11. Сортувати за ціною")
        print("12. Фільтр за матеріалом")
        print("0. Вихід")

        return input("Ваш вибір: ")

    def show_items(self, items):
        if not items:
            print("Нічого не знайдено.")
        else:
            for item in items:
                print(item.get_info())
                print("-" * 30)

    def show_message(self, message):
        print(message)
