from argparse import Namespace
from typing import TYPE_CHECKING

from application.factories.generator import GeneratorFactory
from exceptions.application_errors import WrongArgsError
from infrastucture.repositories.maze_repository import MazeRepository

if TYPE_CHECKING:
    from domain.interfaces.generator import IGenerator
    from domain.maze import Maze


class GenerateCommand:
    """Класс-команда генерации лабиринта."""

    def __init__(self, args: Namespace) -> None:
        if not self.validate_args(args):
            msg = "Неверные аргументы запуска, используйте флаг --help для справки."
            raise WrongArgsError(msg)
        self._args: Namespace = args
        self._repo: MazeRepository = MazeRepository()

    def execute(self) -> None:
        """Метод для выполнения команды."""
        factory: GeneratorFactory = GeneratorFactory()

        generator: IGenerator = factory.create(
            self._args.algorithm, height=self._args.height, width=self._args.width
        )
        maze: Maze = generator.generate()
        self._repo.save(self._args.output, maze)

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
