from typing import NamedTuple

class Point(NamedTuple):
    x: int
    y: int

    def __add__(self, other) -> "Point":
        if isinstance(other, Point):
            return Point(self.x + other.x, self.y + other.y)
        if isinstance(other, tuple) and len(other) == 2:
            return Point(self.x + other[0], self.y + other[1])
        if isinstance(other, int):
            return Point(self.x + other, self.y + other)

    def __sub__(self, other) -> "Point":
        if isinstance(other, Point):
            return Point(self.x - other.x, self.y - other.y)
        if isinstance(other, tuple) and len(other) == 2:
            return Point(self.x - other[0], self.y - other[1])
        if isinstance(other, int):
            return Point(self.x - other, self.y - other)

    def __floordiv__(self, other):
        return Point(self.x // other, self.y // other)

    def distance(self, other: "Point"):
        return abs(self.x - other.x) + abs(self.y - other.y)

    def simple(self):
        return f"{self.x},{self.y}"

    @property
    def r(self):
        """
        Returns Point rotated clockwise
        """
        return Point(self.y, -self.x)

    @property
    def c(self) -> complex:
        return complex(self.x, self.y)

