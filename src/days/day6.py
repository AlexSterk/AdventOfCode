from collections import deque

import networkx as nx
import numpy as np
from matplotlib import pyplot as plt

from src.setup.day import Day
from src.util.solution import solution


class Day6(Day):
    @property
    def day(self):
        return 6

    @solution("922")
    def part1(self) -> object:
        graph = nx.Graph()

        for line in self.input:
            light, connections = line.split("-")
            connections = connections.split(",")
            for c in connections:
                graph.add_edge(light, c)

        degrees = graph.degree()
        corners = [n for n, d in degrees if d == 2]
        assert len(corners) == 4

        c0 = corners[0]
        distance_to_other_corners = sorted([(c, nx.shortest_path_length(graph, c0, c)) for c in corners],
                                           key=lambda x: x[1])
        c0, c1, c2, c3 = distance_to_other_corners
        rows, cols = c1[1], c2[1]
        grid = np.empty((rows + 1, cols + 1), dtype=np.dtypes.StringDType)

        grid[0, 0] = c0[0]
        grid[0, cols] = c1[0]
        grid[rows, 0] = c2[0]
        grid[rows, cols] = c3[0]

        # fill columns
        grid[0:rows + 1, 0] = nx.shortest_path(graph, source=grid[0, 0], target=grid[rows, 0])
        grid[0:rows + 1, cols] = nx.shortest_path(graph, source=grid[0, cols], target=grid[rows, cols])

        # fill columns line by line
        for y in range(rows + 1):
            c0 = grid[y, 0]
            end = grid[y, cols]
            grid[y, 0:cols + 1] = nx.shortest_path(graph, source=c0, target=end)

        x = (cols + 1) // 2
        y = (rows + 1) // 2

        self.grid = grid

        return grid[y, x]

    @solution("33,42")
    def part2(self) -> object:
        grid = self.grid

        # Get coordinates of known points in the grid
        source = np.array([
            np.where(grid == "1"),
            np.where(grid == "2"),
            np.where(grid == "3")
        ]).reshape(3, 2)

        # Corresponding coordinates in the other coordinate system
        target = np.array([
            [47, 30],
            [29, 59],
            [56, 35]
        ])

        # Calculate affine transformation
        A = np.column_stack((source, np.ones(3)))
        params, _, _, _ = np.linalg.lstsq(A, target, rcond=None)

        # Find unknown point
        unknown = np.array(np.where(grid == "2026")).flatten()

        # Transform coordinates
        result = np.append(unknown, 1) @ params

        x, y = np.round(result).astype(int).tolist()
        return f"{x},{y}"


# Day6("test").run()
Day6().run()
