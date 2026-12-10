from pathlib import Path
from PyQt6.QtWidgets import QWidget
from PyQt6 import uic


class CalorieGUI(QWidget):
    """Load the calorie tracker GUI."""

    def __init__(self) -> None:
        super().__init__()
        uic.loadUi(str(Path(__file__).with_name("calorie.ui")), self)
