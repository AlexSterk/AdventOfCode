import heapq
from collections import deque
from functools import cache

import networkx as nx
from scipy.optimize import linear_sum_assignment

from src.setup.day import Day
from src.util import directions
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
            total *= self.min_of_region_pt1(region)
        return total

    def min_of_region_pt1(self, region):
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

    def min_of_region_pt2(self, region):
        region = region.split("\n")
        grid = {x + y * 1j: c for y, line in enumerate(region) for x, c in enumerate(line)}
        robots = tuple(p for p, c in grid.items() if c == '@')

        # Shortest path from each open cell to its own shelter.
        # One shared move changes any robot's distance by at most 1,
        # so the slowest robot is a lower bound on the remaining steps.
        dist = {}
        for shelter, tile in grid.items():
            if tile != 'S':
                continue
            queue = deque([(shelter, 0)])
            dist[shelter] = 0
            while queue:
                pos, steps = queue.popleft()
                for step in directions.complex_cardinal.values():
                    nxt = pos + step
                    if grid.get(nxt, '#') == '#' or nxt in dist:
                        continue
                    dist[nxt] = steps + 1
                    queue.append((nxt, steps + 1))

        def remaining(positions):
            return max(dist[p] for p in positions)

        start = robots
        best = {start: 0}
        tie = 0
        queue = [(remaining(start), 0, tie, start)]
        while queue:
            estimate, steps, _, positions = heapq.heappop(queue)
            if steps != best.get(positions):
                continue
            if estimate == steps:
                return steps
            for step in directions.complex_cardinal.values():
                nxt = tuple(
                    p + step if grid.get(p + step, '#') != '#' else p
                    for p in positions
                )
                new_steps = steps + 1
                if new_steps < best.get(nxt, float('inf')):
                    best[nxt] = new_steps
                    tie += 1
                    heapq.heappush(queue, (new_steps + remaining(nxt), new_steps, tie, nxt))

        return float('inf')

    @solution("1369728000")
    def part2(self) -> object:
        regions = self.raw_input.split("\n\n")
        total = 1
        for region in regions:
            total *= self.min_of_region_pt2(region)
        return total


Day10("test").run()
# Day10().run()
