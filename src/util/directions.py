from src.util.point import Point

cardinal = {
    "N": Point(0, -1),
    "S": Point(0, 1),
    "E": Point(1, 0),
    "W": Point(-1, 0),
}

diagonal = {
    "NE": Point(1, -1),
    "SE": Point(1, 1),
    "SW": Point(-1, 1),
    "NW": Point(-1, -1),
}

all = {**cardinal, **diagonal}

# Same compass, as complex numbers: real is x, imag is y (positive imag is south).
complex_cardinal = {
    d: v.c for d, v in cardinal.items()
}

complex_diagonal = {
    d: v.c for d, v in diagonal.items()
}

complex_all = {**complex_cardinal, **complex_diagonal}
