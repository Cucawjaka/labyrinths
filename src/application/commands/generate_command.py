from argparse import Namespace
from typing import TYPE_CHECKING

from application.factories.generator import GeneratorFactory
from application.factories.graphics import GraphicsFactory
from exceptions.application_errors import WrongArgsError
from infrastucture.renderer import Renderer
from infrastucture.repositories.maze_repository import MazeRepository

if TYPE_CHECKING:
    from domain.interfaces.generator import IGenerator
    from domain.maze import Maze


class GenerateCommand:
    """Класс-команда генерации лабиринта."""

    def __init__(self, args: Namespace) -> None:
        if not self.validate_args(args):
            msg = "Invalid startup arguments, use --help flag for help"
            raise WrongArgsError(msg)
        self._args: Namespace = args
        self._repo: MazeRepository = MazeRepository()

    def execute(self) -> None:
        """Метод для выполнения команды."""
        generator_factory: GeneratorFactory = GeneratorFactory()
        graphics_factory: GraphicsFactory = GraphicsFactory()

        generator: IGenerator = generator_factory.create(
            self._args.algorithm, height=self._args.height, width=self._args.width
        )
        renderer: Renderer = Renderer(graphics_factory.create(self._args.graphics))
        maze: Maze = generator.generate()
        self._repo.save(self._args.output, renderer.render(maze))

    @staticmethod
    def validate_args(args: Namespace) -> bool:
        """Метод для проверки аргументов."""
        return (
            args.width
            and args.width > 0
            and args.height
            and args.height > 0
            and args.algorithm
        )
