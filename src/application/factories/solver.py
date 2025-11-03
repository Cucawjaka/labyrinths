from typing import TYPE_CHECKING

from application.interfaces.base_factory import BaseFactory
from domain.maze import Maze
from domain.solvers.astar import AStarSolver
from domain.solvers.dijkstra import DijkstraSolver
from domain.solvers.tremaux import Tremaux

if TYPE_CHECKING:
    from domain.interfaces.solver import ISolver


class SolverFactory(BaseFactory):
    """Класс-фабрика для создания решателей."""

    def __init__(self, maze: Maze) -> None:
        self._maze: Maze = maze

        self._registry: dict[str, type[ISolver]] = {
            "astar": AStarSolver,
            "dijkstra": DijkstraSolver,
            "tremaux": Tremaux,
        }
        self._error_msg: str = "Unknown algorithm"
