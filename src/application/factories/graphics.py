from application.graphics import SIMPLE_GRAPHICS, UNICODE_GRAPHICS
from application.interfaces.base_factory import BaseFactory
from domain.cell_type import CellType
from exceptions.application_errors import FactoryError


class GraphicsFactory(BaseFactory[dict[CellType, str]]):
    """Класс-фабрика для выбора графики."""

    def __init__(self) -> None:
        self._registry: dict[str, dict[CellType, str]] = {
            "unicode": UNICODE_GRAPHICS,
            "simple": SIMPLE_GRAPHICS,
        }

        self._error_msg: str = "Unknown graphics type"

    def create(self, key: str) -> dict[CellType, str]:
        """Функция создания графики."""
        if graphics := self._registry.get(key):
            return graphics
        msg = f"{self._error_msg}: {key}"
        raise FactoryError(msg)
