import argparse


class HelpAction(argparse.Action):
    """Класс для вывода документации программы."""

    def __call__(
        self,
        parser: argparse.ArgumentParser,
        namespace: argparse.Namespace,  # noqa: ARG002
        values: None,  # noqa: ARG002
        option_string: str | None = None,  # noqa: ARG002
    ) -> None:
        """Метод для вызова класса."""
        self.print_help()
        parser.exit()

    @staticmethod
    def print_help() -> None:
        """Печатает сообщение с документацией."""
        print(
            """Usage: maze-app [-hV] [COMMAND]
Maze generator and solver CLI application.
  -h, --help      Show this help message and exit.
  -V, --version   Print version information and exit.
Commands:
  generate  Generate a maze with specified algorithm and dimensions.
  solve     Solve a maze with specified algorithm and points."""
        )
