from abc import ABC, abstractmethod
from typing import Any


class Validator(ABC):
    def __set_name__(self, owner: type, name: str) -> None:
        self.protected_name = "_" + name

    def __get__(
        self, instance: object, owner: type | None = None
    ) -> Any:
        if instance is None:
            return self
        return getattr(instance, self.protected_name)

    def __set__(self, instance: object, value: Any) -> None:
        self.validate(value)
        setattr(instance, self.protected_name, value)

    @abstractmethod
    def validate(self, value: Any) -> None:
        pass


class Number(Validator):
    def __init__(
        self, minvalue: int | None = None, maxvalue: int | None = None
    ) -> None:
        self.minvalue = minvalue
        self.maxvalue = maxvalue

    def validate(self, value: Any) -> None:
        if type(value) is not int:
            raise TypeError("Value should be integer")
        if self.minvalue is not None and value < self.minvalue:
            raise ValueError(
                f"Value should not be less than {self.minvalue}"
            )
        if self.maxvalue is not None and value > self.maxvalue:
            raise ValueError(
                f"Value should not be greater than {self.maxvalue}"
            )


class OneOf(Validator):
    def __init__(self, *options: str) -> None:
        self.options = options

    def validate(self, value: Any) -> None:
        if value not in self.options:
            raise ValueError(f"Value should be one of {self.options}")


class BurgerRecipe:
    name = OneOf("classic", "cheeseburger", "veggie")
    bun = Number(minvalue=1, maxvalue=2)
    cheese = Number(minvalue=0, maxvalue=4)
    tomato = Number(minvalue=0, maxvalue=10)
    cutlet = Number(minvalue=1, maxvalue=10)
    sauce = Number(minvalue=1, maxvalue=3)

    def __init__(
        self,
        name: str,
        bun: int,
        cheese: int,
        tomato: int,
        cutlet: int,
        sauce: int,
    ) -> None:
        self.name = name
        self.bun = bun
        self.cheese = cheese
        self.tomato = tomato
        self.cutlet = cutlet
        self.sauce = sauce
