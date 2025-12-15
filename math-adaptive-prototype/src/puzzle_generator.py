import random

def generate_puzzle(difficulty):
    if difficulty == "easy":
        a, b = random.randint(1, 9), random.randint(1, 9)
    elif difficulty == "medium":
        a, b = random.randint(10, 50), random.randint(10, 50)
    else:  # hard
        a, b = random.randint(50, 100), random.randint(50, 100)

    question = f"{a} + {b}"
    answer = a + b
    return question, answer
