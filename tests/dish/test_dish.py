from models.ingredient import Ingredient
from src.models.dish import Dish  # noqa: F401, E261, E501
import pytest


# Req 2
def test_dish():

    dish1 = Dish('Feijoada', 15.0)
    dish2 = Dish('Bobó de camarão', 20.0)

    ingredient = Ingredient('feijão preto')
    dish1.add_ingredient_dependency(ingredient, 3)
    assert dish1.recipe == {ingredient: 3}

    assert dish1.name == 'Feijoada'
    assert dish1 == dish1
    assert dish1 != dish2

    assert dish1.get_ingredients() == {ingredient}
    assert len(dish1.get_restrictions()) == 0

    assert hash(dish1) != hash(dish2)
    assert hash(dish1) == hash(dish1)

    assert str(dish1) == "Dish('Feijoada', R$15.00)"

    with pytest.raises(TypeError):
        Dish('Feijoada', '15.0')

    with pytest.raises(ValueError):
        Dish('Feijoada', -15.0)
