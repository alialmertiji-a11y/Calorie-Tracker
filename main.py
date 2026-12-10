import sys
from datetime import date
from PyQt6.QtWidgets import QApplication, QMessageBox
from gui import CalorieGUI
from storage import load_foods, save_foods


class CalorieApp(CalorieGUI):
    """Manage food and calories."""

    def __init__(self) -> None:
        super().__init__()
        self.foods = []
        today = str(date.today())

        for food in load_foods():
            if food["date"] == today:
                self.foods.append(food)

        self.show_foods()

        self.addButton.clicked.connect(self.add_food)
        self.deleteButton.clicked.connect(self.delete_food)
        self.saveButton.clicked.connect(self.save_food)
        self.pushButton.clicked.connect(self.show_history)

    def show_foods(self) -> None:
        """Show foods and total calories."""
        self.foodList.clear()
        total = 0

        for food in self.foods:
            calories = int(food["calories"])
            total += calories
            self.foodList.addItem(
                f'{food["food"]} - {calories} calories'
            )

        self.totalLabel.setText(f"Total Calories: {total}")

    def add_food(self) -> None:
        """Add food."""
        name = self.foodInput.text().strip()

        try:
            calories = int(self.caloriesInput.text())
            if not name or calories <= 0:
                raise ValueError
        except ValueError:
            QMessageBox.warning(self, "Error", "Invalid food or calories")
            return

        self.foods.append({
            "date": str(date.today()),
            "food": name,
            "calories": calories
        })

        self.show_foods()
        self.foodInput.clear()
        self.caloriesInput.clear()

    def delete_food(self) -> None:
        """Delete selected food."""
        index = self.foodList.currentRow()

        if index < 0:
            QMessageBox.warning(self, "Error", "Select food first")
            return

        self.foods.pop(index)
        self.show_foods()

    def save_food(self) -> None:
        """Save food to CSV."""
        try:
            save_foods(self.foods)
            QMessageBox.information(self, "Saved", "Food saved")
        except OSError:
            QMessageBox.warning(self, "Error", "Save failed")

    def show_history(self) -> None:
        """Show calories from previous days."""
        days = {}

        try:
            for food in load_foods():
                day = food["date"]
                if day != str(date.today()):
                    days[day] = days.get(day, 0) + int(food["calories"])
        except (OSError, ValueError, KeyError):
            QMessageBox.warning(self, "Error", "History error")
            return

        message = ""
        for day in sorted(days, reverse=True):
            message += f"{day}: {days[day]} calories\n"

        QMessageBox.information(
            self, "Previous Days", message or "No history yet"
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CalorieApp()
    window.show()
    sys.exit(app.exec())