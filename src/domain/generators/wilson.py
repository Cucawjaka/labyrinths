import random

from domain.cell_type import CellType
from domain.interfaces.generator import IGenerator
from domain.maze import Maze
from domain.point import Point


class WilsonGenerator(IGenerator):
    """Класс-генератор лабиринта алгоритмом Уилсона."""

    def generate(self) -> Maze:
        """Функция для генерации."""
        start_point: Point = self._maze.get_random_point()
        self._maze.set_cell(CellType.EMPTY, start_point)

        unvisited: set[Point] = self._maze.get_set_of_potential_empty_points(
            start_point
        )
        unvisited.discard(start_point)

        while unvisited:
            start_of_path: Point = random.choice(tuple(unvisited))

            current_point: Point = start_of_path
            current_path: list[Point] = [current_point]
            current_path_map: dict[Point, int] = {current_point: 1}

            while current_point in unvisited:
                neighbors: list[Point] = self._maze.get_neighbors(current_point, 2)
                if not neighbors:
                    break

                neighbor: Point = random.choice(neighbors)

                if neighbor in current_path_map:
                    last_correct_ind: int = current_path_map[neighbor]
                    for p in current_path[last_correct_ind:]:
                        current_path_map.pop(p, None)
                    current_path = current_path[:last_correct_ind]
                else:
                    current_path.append(neighbor)
                    current_path_map[neighbor] = len(current_path)

                current_point = neighbor

            prev_point: Point = start_of_path
            for current_point in current_path:
                wall: Point = Point.between(current_point, prev_point)

                self._maze.set_cell(CellType.EMPTY, wall)
                self._maze.set_cell(CellType.EMPTY, current_point)

                unvisited.discard(current_point)
                unvisited.discard(wall)

                prev_point = current_point

        self._set_surfaces(start_point)
        self._maze.set_walls()

        return self._maze
