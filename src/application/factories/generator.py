from typing import TYPE_CHECKING

from application.interfaces.base_factory import BaseFactory
from domain.generators.dfs import DFSGenerator
from domain.generators.prim import PrimGenerator
from domain.generators.wilson import WilsonGenerator

if TYPE_CHECKING:
    from domain.interfaces.generator import IGenerator


class GeneratorFactory(BaseFactory):
    """Класс-фабрика для создания генераторов."""

    def __init__(self) -> None:
        self._registry: dict[str, type[IGenerator]] = {
            "dfs": DFSGenerator,
            "prim": PrimGenerator,
            "wilson": WilsonGenerator,
        }

        self._error_msg: str = "Unknown algorithm"
