import pynvml

def gpu_usage():
    pynvml.nvmlInit()
    handle = pynvml.nvmlDeviceGetHandleByIndex(0)  # первая видеокарта

    gpu_util = pynvml.nvmlDeviceGetUtilizationRates(handle)
    return f"GPU: {gpu_util.gpu}% | VRAM: {gpu_util.memory}%"


