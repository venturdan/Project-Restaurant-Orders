import csv
from models.ingredient import Ingredient
from models.dish import Dish

class MenuData:
    def __init__(self, source_path: str) -> None:
        self.dishes = self.load_dish(source_path)

    def load_dish(self, source_path):
        with open(source_path, 'r') as f:
            opened_file = csv.DictReader(f)
            return self.format_dish(list(opened_file))

    def format_dish(self, data):
        dishes = {}
        for dish in data:
            dish_name = dish['dish']
            price = float(dish['price'])
            ingredient = Ingredient(dish['ingredient'])
            recipe_amount = int(dish['recipe_amount'])

            if dish_name not in dishes:
                dishes[dish_name] = Dish(dish_name, price)
            dishes[dish_name].add_ingredient_dependency(ingredient, recipe_amount)

        return list(dishes.values())

