from domain.cell_type import CellType

SIMPLE_GRAPHICS: dict[CellType, str] = {
    CellType.EMPTY: " ",
    CellType.WALL: "#",
    CellType.IN_PATH: ".",
    CellType.START: "O",
    CellType.END: "X",
    CellType.SWAMP: "~",
    CellType.SAND: ":",
    CellType.COIN: "o",
    CellType.ACCELERATION: "+",
}


UNICODE_GRAPHICS: dict[CellType, str] = {
    CellType.EMPTY: " ",
    CellType.WALL: "░",
    CellType.IN_PATH: "◦",
    CellType.START: "ᘒ",
    CellType.END: "྾",
    CellType.SWAMP: "≋",
    CellType.SAND: "∻",
    CellType.COIN: "ᚖ",
    CellType.ACCELERATION: "»",
}
