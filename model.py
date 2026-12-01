from dinnerware import Dinnerware


class DinnerwareManager:
    def __init__(self):
        self.items = [
            Dinnerware(1, "Тарілка", "Керамік", 120.0, "кераміка", 10),
            Dinnerware(2, "Чашка", "Фарфор", 85.5, "фарфор", 25),
            Dinnerware(3, "Тарілка", "СклоПром", 150.0, "скло", 5)
        ]

    def add_item(self, item):
        for x in self.items:
            if x.id == item.id:
                return False

        self.items.append(item)
        return True

    def remove_item(self, item_id):
        for item in self.items:
            if item.id == item_id:
                self.items.remove(item)
                return True
        return False

    def get_by_name(self, name):
        result = []
        for item in self.items:
            if item.name.lower() == name.lower():
                result.append(item)
        return result

    def get_by_name_and_price(self, name, max_price):
        result = []
        for item in self.items:
            if item.name.lower() == name.lower() and item.price <= max_price:
                result.append(item)
        return result

    def count_by_name(self, name):
        total = 0
        for item in self.items:
            if item.name.lower() == name.lower():
                total += item.quantity
        return total

    def sort_by_price(self):
        self.items.sort(key=lambda item: item.price)
        return self.items

    def filter_by_material(self, material):
        result = []
        for item in self.items:
            if item.material.lower() == material.lower():
                result.append(item)
        return result
