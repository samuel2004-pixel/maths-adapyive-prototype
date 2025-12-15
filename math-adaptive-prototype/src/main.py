from puzzle_generator import generate_puzzle
from tracker import PerformanceTracker
from adaptive_engine import AdaptiveEngine

def main():
    difficulty = "easy"
    tracker = PerformanceTracker()
    engine = AdaptiveEngine()

    for _ in range(5):  # session length
        question, answer = generate_puzzle(difficulty)
        print(f"({difficulty}) Solve: {question}")

        tracker.start_timer()
        user_answer = int(input("Your answer: "))
        time_taken = tracker.stop_timer()

        correct = int(user_answer == answer)
        tracker.log(correct, time_taken, difficulty)

        engine.train_step(correct, time_taken)
        difficulty = engine.decide_difficulty(correct, time_taken, difficulty)

    accuracy, avg_time = tracker.summary()
    print("\n--- Session Summary ---")
    print(f"Accuracy: {accuracy*100:.2f}%")
    print(f"Average Time: {avg_time:.2f} seconds")
    print(f"Recommended Level: {difficulty}")

if __name__ == "__main__":
    main()
