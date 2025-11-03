import random

from domain.cell_type import CellType
from domain.interfaces.generator import IGenerator
from domain.maze import Maze
from domain.point import Point


class DFSGenerator(IGenerator):
    """Класс-генератор лабиринта алгоритмом DFS."""

    def generate(self) -> Maze:
        """Функция для генерации."""
        start_point: Point = self._maze.get_random_point()
        self._maze.set_cell(CellType.EMPTY, start_point)

        visited: set[Point] = {start_point}
        stack = [start_point]

        while stack:
            parent: Point = stack[-1]
            neightbors: list[Point] = self._maze.get_neighbors(stack[-1], 2)
            random.shuffle(neightbors)

            for neightbor in neightbors:
                if neightbor in visited:
                    continue

                wall: Point = Point.between(parent, neightbor)

                self._maze.set_cell(CellType.EMPTY, wall)
                self._maze.set_cell(CellType.EMPTY, neightbor)

                visited.add(neightbor)
                stack.append(neightbor)
                break
            else:
                stack.pop()

        self._set_surfaces(start_point)
        self._maze.set_walls()

        return self._maze
