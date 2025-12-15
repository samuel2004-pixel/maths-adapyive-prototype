import time

class PerformanceTracker:
    def __init__(self):
        self.records = []

    def start_timer(self):
        self.start_time = time.time()

    def stop_timer(self):
        return time.time() - self.start_time

    def log(self, correct, time_taken, difficulty):
        self.records.append({
            "correct": correct,
            "time": time_taken,
            "difficulty": difficulty
        })

    def summary(self):
        total = len(self.records)
        correct = sum(r["correct"] for r in self.records)
        avg_time = sum(r["time"] for r in self.records) / total
        return correct / total, avg_time
