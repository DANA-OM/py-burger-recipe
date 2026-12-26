class Ingredient:
    def __init__(self, minvalue: int = 0, maxvalue: int = 10) -> None:
        self.minvalue = minvalue
        self.maxvalue = maxvalue

    def __set_name__(self, owner: type, name: str) -> None:
        self.protected_name = "_" + name

    def __get__(
        self, instance: object, owner: type | None = None
    ) -> int:
        if instance is None:
            return self
        return getattr(instance, self.protected_name)

    def __set__(self, instance: object, value: int) -> None:
        if type(value) is not int:
            raise TypeError("Ingredient should be integer")
        if not self.minvalue <= value <= self.maxvalue:
            raise ValueError(
                "Ingredient should not be less than "
                f"{self.minvalue} and greater than {self.maxvalue}"
            )
        setattr(instance, self.protected_name, value)


class BurgerRecipe:
    bun = Ingredient(minvalue=1, maxvalue=2)
    cheese = Ingredient(maxvalue=4)
    tomato = Ingredient()
    cutlet = Ingredient(minvalue=1)
    sauce = Ingredient(minvalue=1, maxvalue=3)

    def __init__(
        self,
        bun: int,
        cheese: int,
        tomato: int,
        cutlet: int,
        sauce: int,
    ) -> None:
        self.bun = bun
        self.cheese = cheese
        self.tomato = tomato
        self.cutlet = cutlet
        self.sauce = sauce
