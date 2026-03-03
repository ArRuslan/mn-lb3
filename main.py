import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QTextEdit, QLabel, QHBoxLayout
from speech_worker import SpeechWorker


class SpeechApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Mn-Lb3")
        self.setMinimumSize(600, 400)

        layout = QVBoxLayout()

        self.status_label = QLabel("Ready")
        self.text_area = QTextEdit()
        self.text_area.setReadOnly(True)

        layout.addWidget(self.status_label)
        layout.addWidget(self.text_area)

        self.start_button = QPushButton("Start")
        self.stop_button = QPushButton("Stop")
        buttons_row_layout = QHBoxLayout()
        buttons_row_layout.addWidget(self.start_button)
        buttons_row_layout.addWidget(self.stop_button)
        buttons_row = QWidget()
        buttons_row.setLayout(buttons_row_layout)
        layout.addWidget(buttons_row)

        self.clear_button = QPushButton("Clear")
        self.save_button = QPushButton("Save")
        buttons_row_layout = QHBoxLayout()
        buttons_row_layout.addWidget(self.clear_button)
        buttons_row_layout.addWidget(self.save_button)
        buttons_row = QWidget()
        buttons_row.setLayout(buttons_row_layout)
        layout.addWidget(buttons_row)

        self.setLayout(layout)

        self.worker = SpeechWorker()

        self.start_button.clicked.connect(self.start_recognition)
        self.stop_button.clicked.connect(self.stop_recognition)
        self.clear_button.clicked.connect(self.clear_textarea)

        self.worker.text_recognized.connect(self.update_text)
        self.worker.status_changed.connect(self.update_status)

    def start_recognition(self) -> None:
        if not self.worker.isRunning():
            self.worker.start()

    def stop_recognition(self) -> None:
        if self.worker.isRunning():
            self.worker.stop()

    def update_text(self, text: str) -> None:
        current = self.text_area.toPlainText()
        new_text = f"{current}\n{text}" if current else text
        self.text_area.setPlainText(new_text)

    def update_status(self, status: str) -> None:
        self.status_label.setText(status)

    def clear_textarea(self) -> None:
        self.text_area.setPlainText("")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SpeechApp()
    window.show()
    sys.exit(app.exec())
