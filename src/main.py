import argparse
import logging
from typing import TYPE_CHECKING

from application.factories.command import CommandFactory
from application.utils.help import HelpAction
from exceptions.application_errors import ApplicationError
from exceptions.domain_errors import DomainError
from exceptions.infrastructure_errors import InfrastructureError

if TYPE_CHECKING:
    from application.interfaces.command import ICommand

logging.basicConfig()
logging.getLogger().setLevel(logging.INFO)
logger = logging.getLogger(__name__)


def main() -> None:
    """Точка входа в приложение."""
    parser = argparse.ArgumentParser(
        description="Обработка аргументов.", add_help=False
    )
    parser.add_argument(
        "task_type", type=str, help="Тип решаемой задачи", choices=["generate", "solve"]
    )
    parser.add_argument("-a", "--algorithm", type=str, help="Второе слово")
    parser.add_argument(
        "-w", "--width", type=int, help="Ширина лабиринта", default=None
    )
    parser.add_argument(
        "-h", "--height", type=int, help="Длина лабиринта", default=None
    )
    parser.add_argument(
        "-f", "--file", type=str, help="Файл с описанием лабиринта", default=None
    )
    parser.add_argument(
        "-s", "--start", type=str, help="Начальная точка маршрута", default=None
    )
    parser.add_argument(
        "-e", "--end", type=str, help="Конечная точка маршрута", default=None
    )
    parser.add_argument(
        "-o", "--output", type=str, help="Путь для сохранения лабиринта", default=None
    )

    parser.add_argument("--help", action=HelpAction, nargs=0)
    parser.add_argument(
        "-g",
        "--graphics",
        default="simple",
        const="unicode",
        help="Включение графики",
        action="store_const",
    )

    args = parser.parse_args()

    try:
        command_factory: CommandFactory = CommandFactory()
        command: ICommand = command_factory.create(args.task_type, args=args)
        command.execute()
    except DomainError as e:
        print(e)
        return
    except ApplicationError as e:
        print(e)
        return
    except InfrastructureError as e:
        print(e)
        return


if __name__ == "__main__":
    main()
