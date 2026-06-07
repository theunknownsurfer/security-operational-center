from statistics import mean


class SimpleAnomalyDetector:
    def __init__(self):
        self.history = []

    def add_value(self, value: float):
        self.history.append(value)
        if len(self.history) > 50:
            self.history.pop(0)

    def is_anomalous(self, value: float) -> bool:
        if len(self.history) < 5:
            return False

        avg = mean(self.history)
        return value > (avg * 1.5)