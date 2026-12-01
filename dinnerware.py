class Dinnerware:
    def __init__(self, id, name, manufacturer, price, material, quantity):
        self.id = id
        self.name = name
        self.manufacturer = manufacturer
        self.price = price
        self.material = material
        self.quantity = quantity

    def get_info(self):
        return (f"ID: {self.id}, Назва: {self.name}, "
                f"Виробник: {self.manufacturer}, Ціна: {self.price}, "
                f"Матеріал: {self.material}, Кількість: {self.quantity}")

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "manufacturer": self.manufacturer,
            "price": self.price,
            "material": self.material,
            "quantity": self.quantity
        }
