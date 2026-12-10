from functools import cache

import networkx as nx
from matplotlib import pyplot as plt
from scipy.optimize import linear_sum_assignment

from src.setup.day import Day
from src.util.solution import solution


class Day10(Day):
    @property
    def day(self):
        return 10

    @solution("69670379520")
    def part1(self) -> object:
        regions = self.raw_input.split("\n\n")
        total = 1
        for region in regions:
            total *= self.min_of_region(region)
        return total

    def min_of_region(self, region):
        region = region.split("\n")
        width, height = len(region[0]), len(region)
        rG: nx.Graph = nx.grid_2d_graph(width, height)

        for v in list(rG.nodes):
            x, y = v
            if region[y][x] == '#':
                rG.nodes[v]['color'] = 'black'
                rG.remove_node(v)
        robots = {
            (x,y) for x,y in rG.nodes
            if region[y][x] == '@'
        }
        shelters = {
            (x,y) for x,y in rG.nodes
            if region[y][x] == 'S'
        }
        assert len(robots) == len(shelters)

        @cache
        def distance(source, target):
            try:
                return nx.shortest_path_length(rG, source, target)
            except nx.NetworkXNoPath:
                return float('inf')

        costs = []

        for robot in robots:
            distances = nx.single_source_shortest_path_length(rG, robot)
            costs.append([
                distances.get(shelter, float('inf'))
                for shelter in shelters
            ])

        rows, cols = linear_sum_assignment(costs)

        result = sum(costs[r][c] for r, c in zip(rows, cols))
        return result

    @solution("")
    def part2(self) -> object:
        return None


# Day10("test").run()
Day10().run()
