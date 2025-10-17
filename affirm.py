import random

affirmations = [
    "You are capable of amazing things.",
    "Believe in yourself and all that you are.",
    "Impilo inzima kodwa wena unzima kakhulu"
    "Every day is a fresh start.",
    "You are stronger than you think.",
    "Mistakes are proof that you are trying."
]

def get_affirmation():
    return random.choice(affirmations)

if __name__ == "__main__":
    print("Your Daily Affirmation")
    print(get_affirmation())