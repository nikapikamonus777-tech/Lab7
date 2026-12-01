import pickle
import json
from dinnerware import Dinnerware


class FileManager:
    def save_binary(self, items):
        try:
            with open("dinnerware.dat", "wb") as file:
                pickle.dump(items, file)
            return True
        except Exception:
            return False

    def load_binary(self):
        try:
            with open("dinnerware.dat", "rb") as file:
                return pickle.load(file)
        except FileNotFoundError:
            print("Бінарний файл не знайдено.")
            return None
        except Exception:
            print("Помилка читання файлу.")
            return None

    def save_json(self, items):
        try:
            data = []
            for item in items:
                data.append(item.to_dict())

            with open("dinnerware.json", "w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=4)

            return True
        except Exception:
            return False

    def load_json(self):
        try:
            with open("dinnerware.json", "r", encoding="utf-8") as file:
                data = json.load(file)

            items = []
            for item in data:
                items.append(Dinnerware(
                    item["id"],
                    item["name"],
                    item["manufacturer"],
                    item["price"],
                    item["material"],
                    item["quantity"]
                ))

            return items
        except FileNotFoundError:
            print("JSON-файл не знайдено.")
            return None
        except Exception:
            print("Помилка читання JSON-файлу.")
            return None
