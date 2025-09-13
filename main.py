import sys 
import random
from random import randint

from PySide6.QtWidgets import QWidget, QVBoxLayout, QApplication, QLabel, QPushButton
from PySide6.QtCore import Qt, Slot, QTimer

from get_cpu_info import cpu_usage, ram_usage
from get_gpu_info import gpu_usage

class MyWidget(QWidget):
    def __init__(self):
        super().__init__()
        
        self.layout = QVBoxLayout(self)
        self.layout.setSpacing(0)
        self.layout.setContentsMargins(0, 0, 0, 0)

        self.system_info_label = QLabel("CPU ...;  RAM ...;  GPU ... | VRAM ...;")
        self.system_info_label.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        self.system_info_label.setFixedHeight(20)

        self.system_info_label.setStyleSheet("color: lime; font-weight: bold;")

        self.layout.addWidget(self.system_info_label)

        self.setWindowFlags(
            Qt.FramelessWindowHint |    # без рамки
            Qt.WindowStaysOnTopHint      # убирает из панели задач
        )
        self.setAttribute(Qt.WA_TranslucentBackground)  # прозрачный фон
        self.setFixedSize(300, 20)  # компактное окно под один лейбл
        self.move(10, 10)

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_system_info)
        self.timer.start(500)


    @Slot()
    def magic(self):
        self.hello_label.setText(random.choice(self.hello_text))


    @Slot()
    def cpu_info(self):
        self.cpu_label.setText(str(randint(10, 20)) + "%")


    def update_system_info(self):
        system_info = f"{cpu_usage()}; {ram_usage()}; {gpu_usage()};"
        self.system_info_label.setText(system_info)


if __name__ == "__main__":
    app = QApplication([])

    widget = MyWidget()
    widget.show()

    sys.exit(app.exec())