import heapq
from typing import TYPE_CHECKING

from domain.interfaces.solver import INF, ISolver
from domain.path import Path
from exceptions.domain_errors import SolverError

if TYPE_CHECKING:
    from domain.point import Point


class DijkstraSolver(ISolver):
    """Класс для решения лабиринта алгоритмом Дейкстры."""

    def solve(self) -> Path:
        """Функция для решения лабиринта."""
        if not self._start or not self._end:
            raise SolverError

        heap: list[tuple[int, int, Point]] = []
        heapq.heappush(heap, (0, next(self._counter), self._start))

        distances: dict[Point, int] = {self._start: 0}
        parents: dict[Point, Point] = {}

        while heap:
            current_distance, _, current_point = heapq.heappop(heap)

            if current_distance > distances.get(current_point, INF):
                continue

            if current_point == self._end:
                break

            for neighbor in self._maze.get_neighbors(current_point):
                if self._maze.is_cell_wall(neighbor):
                    continue

                new_distance: int = current_distance + 1
                if neighbor not in distances or new_distance < distances.get(
                    neighbor, INF
                ):
                    distances[neighbor] = new_distance
                    parents[neighbor] = current_point
                    heapq.heappush(heap, (new_distance, next(self._counter), neighbor))

        return self._make_path(parents)
