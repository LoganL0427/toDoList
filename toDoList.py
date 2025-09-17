from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QCheckBox, QLabel, QLineEdit, QPushButton, QScrollArea
)
from PyQt5.QtCore import Qt
import sys

class TodoApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Logan's Epic To Do List")

        self.main_layout = QVBoxLayout()

        input_layout = QHBoxLayout()
        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Enter a Task")
        self.add_button = QPushButton("Add Task!")
        input_layout.addWidget(self.task_input)
        input_layout.addWidget(self.add_button)

        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.task_container = QWidget()
        self.task_layout = QVBoxLayout(self.task_container)
        self.scroll_area.setWidget(self.task_container)

        self.main_layout.addLayout(input_layout)
        self.main_layout.addWidget(self.scroll_area)
        self.setLayout(self.main_layout)

        self.add_button.clicked.connect(self.add_task)

    def add_task(self):
        text = self.task_input.text().strip()
        if not text:
            return

        label = QLabel(text)
        label.setTextFormat(Qt.RichText)

        task_row = QHBoxLayout()

        checkbox = QCheckBox()

        delete_button = QPushButton("Delete")

        checkbox.stateChanged.connect(lambda state, lbl=label, txt=text: self.toggle_strike(lbl, text, state))
        #lbl sets a label so the computer knows what line to perform the action on instead of getting confused and performing actions on the wrong thing
        #txt saves the initial text so that you can go back to it if you want to undo the action
        #state accepts the value when the checkbox is clicked to perform the desired action(line through the text)

        task_row.addWidget(checkbox)
        task_row.addWidget(label)
        task_row.addWidget(delete_button)

        task_widget = QWidget()
        task_widget.setLayout(task_row)

        self.task_layout.addWidget(task_widget)

        self.task_input.clear()

        delete_button.clicked.connect(lambda _, w=task_widget: self.delete_task(w))
        #w is the same as lbl, but w stands for widget which is why we are using it here instead.

    def toggle_strike(self, label, text, state):
        """Strikes through the label if checkbox is checked, else restores text."""
        if state == Qt.Checked:
            label.setText(f"<span style='color:gray'><s>{text}</s></span>")
        else:
            label.setText(text)

    def delete_task(self, widget):
        self.task_layout.removeWidget(widget)
        widget.setParent(None)
        widget.deleteLater()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = TodoApp()
    window.show()
    sys.exit(app.exec_())
