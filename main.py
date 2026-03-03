import signal
import sys

from PySide6.QtCore import QObject
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QTextEdit, QLabel, QHBoxLayout, \
    QFileDialog
from speech_worker import SpeechWorker


class SpeechApp(QWidget):
    def __init__(self, parent: QObject | None = None) -> None:
        super().__init__(parent)

        self.setWindowTitle("Mn-Lb3")
        self.setMinimumSize(600, 400)

        layout = QVBoxLayout(self)

        self.status_label = QLabel("Ready")
        self.text_area = QTextEdit(self)
        self.text_area.setReadOnly(True)

        layout.addWidget(self.status_label)
        layout.addWidget(self.text_area)

        self.start_button = QPushButton("Start", self)
        self.stop_button = QPushButton("Stop", self)
        buttons_row_layout = QHBoxLayout()
        buttons_row_layout.addWidget(self.start_button)
        buttons_row_layout.addWidget(self.stop_button)
        buttons_row = QWidget()
        buttons_row.setLayout(buttons_row_layout)
        layout.addWidget(buttons_row)

        self.clear_button = QPushButton("Clear", self)
        self.save_button = QPushButton("Save", self)
        buttons_row_layout = QHBoxLayout()
        buttons_row_layout.addWidget(self.clear_button)
        buttons_row_layout.addWidget(self.save_button)
        buttons_row = QWidget()
        buttons_row.setLayout(buttons_row_layout)
        layout.addWidget(buttons_row)

        self.setLayout(layout)

        self.worker = SpeechWorker(self)

        self.start_button.clicked.connect(self.start_recognition)
        self.stop_button.clicked.connect(self.stop_recognition)
        self.clear_button.clicked.connect(self.clear_textarea)
        self.save_button.clicked.connect(self.save_recognized)

        self.worker.text_recognized.connect(self.update_text)
        self.worker.status_changed.connect(self.update_status)
        self.worker.started.connect(self.worker_started)
        self.worker.finished.connect(self.worker_stopped)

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

    def save_recognized(self) -> None:
        dialog = QFileDialog(self, "File to save")
        file_name, _ = dialog.getSaveFileName()
        if not file_name:
            return
        with open(file_name, "w", encoding="utf8") as f:
            f.write(self.text_area.toPlainText())

    def worker_started(self) -> None:
        self.start_button.setDisabled(True)
        self.stop_button.setDisabled(False)

    def worker_stopped(self) -> None:
        self.start_button.setDisabled(False)
        self.stop_button.setDisabled(True)


def main() -> None:
    signal.signal(signal.SIGINT, signal.SIG_DFL)
    app = QApplication(sys.argv)
    window = SpeechApp()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
