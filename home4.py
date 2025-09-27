import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QListWidget, QMessageBox
)

class TodoApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Простой To-Do список")
        self.setGeometry(100, 100, 400, 300)
        self.init_ui()

    def init_ui(self):
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        self.input_field = QLineEdit()
        self.layout.addWidget(self.input_field)

        self.add_button = QPushButton("Добавить")
        self.add_button.clicked.connect(self.add_task)
        self.layout.addWidget(self.add_button)

        self.list_widget = QListWidget()
        self.list_widget.itemDoubleClicked.connect(self.load_task_to_input)
        self.layout.addWidget(self.list_widget)

        self.buttons_layout = QHBoxLayout()
        self.edit_button = QPushButton("Редактирировать")
        self.edit_button.clicked.connect(self.edit_task)
        self.delete_button = QPushButton("Удалить")
        self.delete_button.clicked.connect(self.delete_task)
        self.clear_button = QPushButton("Очистить всё")
        self.clear_button.clicked.connect(self.clear_tasks)

        self.buttons_layout.addWidget(self.edit_button)
        self.buttons_layout.addWidget(self.delete_button)
        self.buttons_layout.addWidget(self.clear_button)
        self.layout.addLayout(self.buttons_layout)

    def add_task(self):
        text = self.input_field.text().strip()
        if text == "":
            QMessageBox.warning(self, "Ошибка", "Введите текст задачи!")
            return
        self.list_widget.addItem(text)
        self.input_field.clear()

    def edit_task(self):
        selected_items = self.list_widget.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Ошибка", "Выберите задачу для редактирования!")
            return
        text = self.input_field.text().strip()
        if text == "":
            QMessageBox.warning(self, "Ошибка", "Введите текст задачи!")
            return
        selected_items[0].setText(text)
        self.input_field.clear()

    def delete_task(self):
        selected_items = self.list_widget.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Ошибка", "Выберите задачу для удаления!")
            return
        reply = QMessageBox.question(
            self, "Подтверждение", "Вы точно хотите удалить выбранную задачу?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            for item in selected_items:
                self.list_widget.takeItem(self.list_widget.row(item))

    def clear_tasks(self):
        if self.list_widget.count() == 0:
            return
        reply = QMessageBox.question(
            self, "Подтверждение", "Вы точно хотите очистить весь список?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.list_widget.clear()

    def load_task_to_input(self, item):
        self.input_field.setText(item.text())

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TodoApp()
    window.show()
    sys.exit(app.exec())
