class Item:
    def __init__(self, name, weight, price):
        self.name = name
        self.weight = weight
        self.price = price

    def __add__(self, other):
        return self.price + other.price

    def __lt__(self, other):
        return self.weight < other.weight

    def __eq__(self, other):
        return self.name == other.name

    def __str__(self):
        return f'{self.name} (вес: {self.weight}, цена: {self.price})'


class Inventory:
    def __init__(self, items=None):
        if items is None:
            self.items = []
        else:
            self.items = items

    def __add__(self, item):
        new_items = self.items + [item]
        return Inventory(new_items)

    def __str__(self):
        names = [item.name for item in self.items]
        return f'Инвентарь: {names}'


sword = Item('Меч', 5, 100)
shield = Item('Щит', 8, 150)
sword2 = Item('Меч', 6, 120)

print(sword)
print('Общая цена', sword + shield)
print('легче', sword < shield)
print('Одинаковые', sword == sword2)

inv = Inventory()
inv = inv + sword
inv = inv + shield
print(inv)
