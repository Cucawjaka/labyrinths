from typing import TYPE_CHECKING

from domain.interfaces.solver import ISolver
from domain.path import Path
from exceptions.domain_errors import SolverError

if TYPE_CHECKING:
    from domain.point import Point


class Tremaux(ISolver):
    """Класс для решения лабиринта алгоритмом Тремо."""

    def solve(self) -> Path:
        """Функция для решения лабиринта."""
        if not self._start or not self._end:
            raise SolverError

        visited: set[Point] = {self._start}
        double_visited: set[Point] = set()
        parents: dict[Point, Point] = {}

        stack: list[Point] = [self._start]

        while stack:
            current: Point = stack[-1]

            if current == self._end:
                break

            if not_double_visited_neighbors := [
                neighbor
                for neighbor in self._maze.get_neighbors(current)
                if not self._maze.is_cell_wall(neighbor)
                and neighbor not in double_visited
            ]:
                for neighbor in not_double_visited_neighbors:
                    if neighbor not in visited:
                        next_cell: Point = neighbor
                        break
                else:
                    next_cell: Point = not_double_visited_neighbors[0]

                if next_cell not in parents:
                    parents[next_cell] = current

                stack.append(next_cell)

                (
                    double_visited.add(next_cell)
                    if next_cell in visited
                    else visited.add(next_cell)
                )
            else:
                double_visited.add(current)
                stack.pop()

        return self._make_path(parents)
