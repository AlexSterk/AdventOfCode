from typing import NamedTuple

class Point(NamedTuple):
    x: int
    y: int

    def __add__(self, other: "Point") -> "Point":
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Point") -> "Point":
        return Point(self.x - other.x, self.y - other.y)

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

