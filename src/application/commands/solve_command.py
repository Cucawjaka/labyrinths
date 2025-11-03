from argparse import Namespace
from typing import TYPE_CHECKING

from application.factories.graphics import GraphicsFactory
from application.factories.solver import SolverFactory
from domain.point import Point
from exceptions.application_errors import WrongArgsError
from infrastucture.renderer import Renderer
from infrastucture.repositories.maze_repository import MazeRepository

if TYPE_CHECKING:
    from domain.interfaces.solver import ISolver
    from domain.maze import Maze
    from domain.path import Path


class SolveCommand:
    """Класс-команда решения лабиринта."""

    def __init__(self, args: Namespace) -> None:
        if not self.validate_args(args):
            msg = "Invalid startup arguments, use --help flag for help"
            raise WrongArgsError(msg)
        self._args: Namespace = args
        self._repo: MazeRepository = MazeRepository()

    def execute(self) -> None:
        """Метод для выполнения команды."""
        maze: Maze = self._repo.load(self._args.file)
        solver_factory: SolverFactory = SolverFactory(maze)
        graphics_factory: GraphicsFactory = GraphicsFactory()

        solver: ISolver = solver_factory.create(self._args.algorithm, maze=maze)

        solver.set_start(Point.from_str(self._args.start))
        solver.set_end(Point.from_str(self._args.end))
        path: Path = solver.solve()
        maze.accept_path(path)

        renderer: Renderer = Renderer(graphics_factory.create(self._args.graphics))
        self._repo.save(self._args.output, renderer.render(maze))

    @staticmethod
    def validate_args(args: Namespace) -> bool:
        """Метод для проверки аргументов."""
        return args.file and args.algorithm and args.start and args.end
