from __future__ import annotations

from typing import Iterator


class Vec2:
    """le créateur de vecteurs pour notre map et nos entités
    merci à Laurent :) """

    def __init__(self, x: float = 0, y: float = 0):
        if isinstance(x, tuple):
            self.x = x[0]
            self.y = x[1]
        self.x = x
        self.y = y

    def __add__(self, other: Vec2 | float | tuple) -> Vec2:
        """ addition de deux vecteurs """
        if isinstance(other, Vec2):
            return Vec2(self.x + other.x, self.y + other.y)
        elif isinstance(other, tuple):
            return Vec2(self.x + other[0], self.y + other[1])
        return Vec2(self.x + other, self.y + other)

    def __iadd__(self, other):
        """addition de vecteurs """
        return self + other

    def __radd__(self, other: Vec2 | float) -> Vec2:
        if isinstance(other, Vec2):
            return Vec2(self.x + other.x, self.y + other.y)
        elif isinstance(other, tuple):
            return Vec2(self.x + other[0], self.y + other[1])
        return Vec2(self.x + other, self.y + other)

    def __sub__(self, other: Vec2 | float) -> Vec2:
        """Soustraction de vecteurs"""
        if isinstance(other, Vec2):
            return Vec2(self.x - other.x, self.y - other.y)
        elif isinstance(other, tuple):
            return Vec2(self.x - other[0], self.y - other[1])
        return Vec2(self.x - other, self.y - other)

    def __isub__(self, other):
        return self - other

    def __rsub__(self, other : tuple):
        if isinstance(other, tuple):
            return Vec2(other[0] - self.x, other[1] - self.y)
        return NotImplemented

    def __mul__(self, other: Vec2 | float) -> Vec2:
        """multiplication de vecteurs"""
        if isinstance(other, Vec2):
            return Vec2(self.x * other.x, self.y * other.y)
        elif isinstance(other, tuple):
            return Vec2(self.x * other[0], self.y * other[1])
        return Vec2(self.x * other, self.y * other)

    def __imul__(self, other):

        return self * other
    def __truediv__(self, other: Vec2 | float) -> Vec2 :
        if isinstance(other, Vec2):
            return Vec2(self.x / other.x, self.y / other.y)
        elif isinstance(other, tuple):
            return Vec2(self.x / other[0], self.y / other[1])
        return Vec2(self.x / other, self.y / other)

    def __itruediv__(self, other):
        return self / other

    def __hash__(self):
        return hash((self.x, self.y))

    def __iter__(self) -> Iterator[float]:
        yield self.x
        yield self.y

    def __eq__(self, other : Vec2):
        print(type(other))
        return self.x == other.x and self.y == other.y

    def __mod__(self, other):
        return Vec2(self.x % other, self.y % other)

    def __rmod__(self, other):
        self.x %= other
        self.y %= other

    def min(self, other : float) -> Vec2:
        return Vec2(min(self.x, other), min(self.y, other))

    def max(self, other : float) -> Vec2:
        return Vec2(max(self.x, other), max(self.y, other))

    def to_int(self):
        self.x = int(self.x)
        self.y = int(self.y)
        return self

    def __str__(self):
        return f"Vec2({self.x}, {self.y})"

    def to_tuple(self) -> tuple[float, float]:
        return self.x, self.y
