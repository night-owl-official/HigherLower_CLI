import random

from art import logo_text, vs_text
from data import data

if __name__ == "__main__":
    print(logo_text)

    game_running = True
    score = 0

    while game_running:
        random_entry_a = random.choice(data)
        random_entry_b = random.choice(data)

        while random_entry_b["name"] == random_entry_a["name"]:
            random_entry_b = random.choice(data)

        print(f"Compare A: {random_entry_a['name']}, a {random_entry_a['description']}, from {random_entry_a['country']}")
        print(vs_text)
        print(f"Against B: {random_entry_b['name']}, a {random_entry_b['description']}, from {random_entry_b['country']}")

        user_answer = input("Who has more followers? Type 'A' or 'B': ").lower()

        print('\n' * 100)
        print(logo_text)

        if user_answer == 'a':
            if random_entry_a['followers_count'] > random_entry_b['followers_count']:
                score += 1
                print(f"You are right! Your score is {score}")
            else:
                print(f"You are wrong! Your score is {score}")
                game_running = False
                score = 0
        elif user_answer == 'b':
            if random_entry_b['followers_count'] > random_entry_a['followers_count']:
                score += 1
                print(f"You are right! Your score is {score}")
            else:
                print(f"You are wrong! Your score is {score}")
                game_running = False
                score = 0
