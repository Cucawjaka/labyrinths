import pytest

from domain.cell_type import CellType
from domain.maze import Maze
from domain.solvers.astar import AStarSolver
from domain.solvers.dijkstra import DijkstraSolver


@pytest.fixture
def mock_maze() -> Maze:
    """Фикстура возвращает искусственно сделанный лабиринт."""
    maze: Maze = Maze(3, 3)
    maze._maze[0][0] = CellType.EMPTY
    maze._maze[0][1] = CellType.EMPTY
    maze._maze[0][2] = CellType.EMPTY

    return maze


@pytest.fixture
def astar(mock_maze: Maze) -> AStarSolver:
    """Фикстура возвращает экземпляр класса-решателя алгоритмом A*."""
    return AStarSolver(mock_maze)


@pytest.fixture
def dijkstra(mock_maze: Maze) -> DijkstraSolver:
    """Фикстура возвращает экземпляр класса-решателя алгоритмом Дейкстры."""
    return DijkstraSolver(mock_maze)
