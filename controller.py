
from dinnerware import Dinnerware
from model import DinnerwareManager
from file_manager import FileManager
from view import DinnerwareView


class DinnerwareController:
    def __init__(self):
        self.manager = DinnerwareManager()
        self.file = FileManager()
        self.view = DinnerwareView()

    def run(self):
        while True:
            choice = self.view.show_menu()

            if choice == "1":
                try:
                    data = self.view.add_item_data()
                    item = Dinnerware(*data)

                    if self.manager.add_item(item):
                        self.view.show_message("Посуд додано!")
                    else:
                        self.view.show_message("Такий ID вже існує.")
                except ValueError:
                    self.view.show_message("Неправильні дані!")

            elif choice == "2":
                item_id = self.view.get_id()

                if self.manager.remove_item(item_id):
                    self.view.show_message("Посуд видалено!")
                else:
                    self.view.show_message("Посуд не знайдено.")

            elif choice == "3":
                self.view.show_items(self.manager.items)

            elif choice == "4":
                name = self.view.get_name()
                result = self.manager.get_by_name(name)
                self.view.show_items(result)

            elif choice == "5":
                name = self.view.get_name()
                price = self.view.get_price()
                result = self.manager.get_by_name_and_price(name, price)
                self.view.show_items(result)

            elif choice == "6":
                name = self.view.get_name()
                total = self.manager.count_by_name(name)
                self.view.show_message(f"Загальна кількість: {total}")

            elif choice == "7":
                if self.file.save_binary(self.manager.items):
                    self.view.show_message("Дані збережено!")
                else:
                    self.view.show_message("Помилка збереження!")

            elif choice == "8":
                items = self.file.load_binary()
                if items is not None:
                    self.manager.items = items
                    self.view.show_message("Дані завантажено!")

            elif choice == "9":
                if self.file.save_json(self.manager.items):
                    self.view.show_message("JSON збережено!")
                else:
                    self.view.show_message("Помилка збереження!")

            elif choice == "10":
                items = self.file.load_json()
                if items is not None:
                    self.manager.items = items
                    self.view.show_message("Дані завантажено!")

            elif choice == "11":
                self.view.show_items(self.manager.sort_by_price())

            elif choice == "12":
                material = self.view.get_material()
                result = self.manager.filter_by_material(material)
                self.view.show_items(result)

            elif choice == "0":
                self.view.show_message("Програму завершено.")
                break

            else:
                self.view.show_message("Неправильний вибір!")
