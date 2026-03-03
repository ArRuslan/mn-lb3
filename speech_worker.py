import speech_recognition as sr
from speech_recognition.recognizers.google import recognize_legacy
from PySide6.QtCore import QThread, Signal


class SpeechWorker(QThread):
    text_recognized = Signal(str)
    status_changed = Signal(str)

    def __init__(self):
        super().__init__()
        self._running = False

    def run(self):
        self._running = True
        self.status_changed.emit("Adjusting for ambient noise...")

        recognizer = sr.Recognizer()
        recognizer.energy_threshold = 300
        recognizer.dynamic_energy_threshold = True

        mic = sr.Microphone()

        with mic as source:
            recognizer.adjust_for_ambient_noise(source)
            self.status_changed.emit("Listening...")

            while self._running:
                try:
                    audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)

                    self.status_changed.emit("Recognizing...")
                    text = recognize_legacy(recognizer, audio, language="uk-UA")

                    self.text_recognized.emit(text)
                    self.status_changed.emit("Listening...")

                except sr.WaitTimeoutError:
                    continue
                except sr.UnknownValueError:
                    self.status_changed.emit("Could not understand audio")
                except sr.RequestError:
                    self.status_changed.emit("Network error")

        self.status_changed.emit("Stopped")

    def stop(self):
        self._running = False
