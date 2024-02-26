from src.models.ingredient import Ingredient, Restriction  # noqa: F401, E261, E501


# Req 1
def test_ingredient():
    ing1 = Ingredient("sal")
    ing2 = Ingredient("pimenta")
    ing3 = Ingredient("sal")

    assert ing1.restrictions == set()

    assert str(ing1) == "Ingredient('sal')"

    assert ing1 != ing2
    assert ing1 == ing3

    assert ing1.name == "sal"
    assert hash(ing1) != hash(ing2)
    assert hash(ing1) == hash(ing3)
