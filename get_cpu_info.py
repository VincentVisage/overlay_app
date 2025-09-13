import psutil
import pynvml

import time


def cpu_usage():
    cpu_info = psutil.cpu_percent(interval=0.5)
    return f"CPU: {cpu_info}%"


def ram_usage():
    vram_info = psutil.virtual_memory().percent
    return f"RAM: {vram_info}%"

