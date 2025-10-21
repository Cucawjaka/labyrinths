from typing import TYPE_CHECKING

from application.commands.generate_command import GenerateCommand
from application.commands.solve_command import SolveCommand
from application.interfaces.base_factory import BaseFactory

if TYPE_CHECKING:
    from application.interfaces.command import ICommand


class CommandFactory(BaseFactory):
    """Класс-фабрика для создания команд."""

    def __init__(self) -> None:
        self._registry: dict[str, type[ICommand]] = {
            "generate": GenerateCommand,
            "solve": SolveCommand,
        }

        self._error_msg: str = "Неизвестная команда"
