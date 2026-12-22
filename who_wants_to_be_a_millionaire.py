# Who Wants to Be a Millionaire? – Python Terminal Edition

import random
import time
import msvcrt

# ---------------- QUESTIONS ----------------

questions = [
    [
        "Who is Krishna?", 
        "GOD", 
        "Friend", 
        "Creator", 
        "Writer", 
        1
    ],
    [
        "What is the capital of India?", 
        "Mumbai", 
        "New Delhi", 
        "Kolkata", 
        "Chennai", 
        2
    ],
    [
        "Which planet is known as the Red Planet?",
        "Venus",
        "Jupiter",
        "Mars",
        "Saturn",
        3,
    ],
    [
        "Who wrote the Indian National Anthem?",
        "Bankim Chandra Chatterjee",
        "Sarojini Naidu",
        "Subhas Chandra Bose",
        "Rabindranath Tagore",
        4,
    ],
    [
        "What is the chemical symbol for Water?", 
        "H2O", 
        "CO2", 
        "O2", 
        "NaCl", 
        1
    ],
    [
        "Which language is used primarily for Data Science and AI?",
        "HTML",
        "Python",
        "CSS",
        "SQL",
        2,
    ],
    [
        "How many continents are there on Earth?", 
        "5", 
        "6", 
        "7", 
        "8", 
        3
    ],
    [
        "Which is the largest mammal in the world?",
        "African Elephant",
        "Giraffe",
        "Hippopotamus",
        "Blue Whale",
        4,
    ],
    [
        "Who is known as the Father of the Indian Constitution?",
        "Dr. B.R. Ambedkar",
        "Mahatma Gandhi",
        "Jawaharlal Nehru",
        "Sardar Patel",
        1,
    ],
    [
        "What is the boiling point of water at sea level?",
        "50°C",
        "100°C",
        "150°C",
        "200°C",
        2,
    ],
    [
        "Which festival is known as the Festival of Lights in India?",
        "Holi",
        "Eid",
        "Diwali",
        "Navratri",
        3,
    ],
]

# ---------------- PRIZE MONEY ----------------
prizes = [1000, 2000, 3000, 5000, 10000, 20000, 40000, 80000, 160000, 320000, 1000000]
# ---------------- SAFE LEVELS ----------------
safe_levels = {5: 10000, 10: 320000}
TIME_LIMIT = 30
# ---------------- DISPLAY OPTIONS ----------------

def display_options(question, removed_options):
    labels = ["A", "B", "C", "D"]
    for i in range(1, 5):
        if i in removed_options:
            print(f"{labels[i-1]}. Removed")
        else:
            print(f"{labels[i-1]}. {question[i]}")

# ---------------- TIMER ----------------

def get_answer(deadline):
    answer = ""
    last_time = -1

    while time.time() < deadline:
        remaining = int(deadline - time.time()) + 1

        if remaining != last_time:
            print(
                f"\rTime Left: {remaining} seconds | Answer: {answer}   ",
                end="",
                flush=True,
            )
            last_time = remaining
        if msvcrt.kbhit():
            key = msvcrt.getwch()
            if key == "\r":
                print()
                return answer
            elif key == "\b":
                answer = answer[:-1]
            elif key.isprintable():
                answer += key
        time.sleep(0.05)
    print("\nTime is up!")
    return None

# ---------------- 50:50 LIFELINE ----------------

def fifty_fifty(question):
    correct_answer = question[5]
    wrong_options = [1, 2, 3, 4]
    wrong_options.remove(correct_answer)
    removed_options = random.sample(wrong_options, 2)
    print("\n50:50 LIFELINE ACTIVATED!")
    return removed_options

# ---------------- ASK THE AUDIENCE ----------------

def audience_poll(question):
    correct_answer = question[5]
    correct_percentage = random.randint(45, 75)
    remaining = 100 - correct_percentage
    first = random.randint(0, remaining)
    second = random.randint(0, remaining - first)
    third = remaining - first - second
    wrong_percentages = [first, second, third]
    wrong_options = [1, 2, 3, 4]
    wrong_options.remove(correct_answer)
    random.shuffle(wrong_options)
    percentages = [0, 0, 0, 0]
    percentages[correct_answer - 1] = correct_percentage
    for i in range(3):
        percentages[wrong_options[i] - 1] = wrong_percentages[i]
    print("\nASK THE AUDIENCE - POLL RESULTS")
    for i in range(4):
        print(f"Option {i+1}: {percentages[i]}%")
    print(f"Total: {sum(percentages)}%")

# ---------------- SAFE PRIZE ----------------

def get_safe_prize(correct_answers):
    prize = 0
    for level, amount in safe_levels.items():
        if correct_answers >= level:
            prize = amount
    return prize

# ---------------- SCOREBOARD ----------------

def scoreboard(total, correct, wrong, skipped, prize):
    print("\n" + "=" * 45)
    print("              FINAL SCOREBOARD")
    print("=" * 45)
    print(f"Total Questions : {total}")
    print(f"Correct Answers : {correct}")
    print(f"Wrong Answers   : {wrong}")
    print(f"Skipped         : {skipped}")
    print("-" * 45)
    print(f"TOTAL WINNINGS  : ₹{prize:,}")
    print("=" * 45)

# ---------------- MAIN GAME ----------------

def play_game():
    game_questions = random.sample(questions, len(questions))
    correct_answers = 0
    wrong_answers = 0
    skipped_questions = 0
    used_5050 = False
    used_poll = False
    total_questions = len(game_questions)
    total_prize = 0
    game_quit = False
    print("\n" + "=" * 55)
    print("       WHO WANTS TO BE A MILLIONAIRE?")
    print("=" * 55)
    print("\nAVAILABLE LIFELINES")
    print("L = 50:50")
    print("P = Ask the Audience")
    print("Q = Walk Away")
    print(f"\nTime Limit: {TIME_LIMIT} seconds per question")

    # Question loop

    for i, question in enumerate(game_questions):
        print("\n" + "-" * 55)
        print(f"\nQUESTION {i+1}: {question[0]}")
        removed_options = []
        display_options(question, removed_options)
        print("\nEnter 1-4 for answer | L | P | Q")
        deadline = time.time() + TIME_LIMIT

        while True:
            answer = get_answer(deadline)
            # TIME OUT
            if answer is None:
                skipped_questions += 1
                total_prize = get_safe_prize(correct_answers)
                break
            answer = answer.strip().upper()
            # WALK AWAY
            if answer == "Q":
                print("\nYou decided to WALK AWAY!")
                total_prize = get_safe_prize(correct_answers)
                game_quit = True
                break
            # 50:50 LIFELINE
            elif answer == "L":
                if not used_5050:
                    removed_options = fifty_fifty(question)
                    used_5050 = True
                    display_options(question, removed_options)
                else:
                    print("\n50:50 Lifeline already used!")

            # ASK THE AUDIENCE

            elif answer == "P":
                if not used_poll:
                    audience_poll(question)
                    used_poll = True
                else:
                    print("\nAsk the Audience already used!")

            # CHECK ANSWER

            elif answer in ["1", "2", "3", "4"]:
                answer = int(answer)
                if answer in removed_options:
                    print("\nThis option has been removed!")
                    continue

                if answer == question[5]:
                    correct_answers += 1
                    total_prize = prizes[i]
                    print("\nCORRECT ANSWER!")
                    print(f"You won ₹{prizes[i]:,}")

                    # SAFE LEVEL CHECK

                    if i + 1 in safe_levels:
                        print("\nCONGRATULATIONS!")
                        print("YOU HAVE REACHED A SAFE LEVEL!")
                        print(f"Guaranteed Prize: ₹{safe_levels[i+1]:,}")
                else:
                    wrong_answers += 1
                    print("\nWRONG ANSWER!")
                    print(f"Correct option was: {question[5]}")
                    total_prize = get_safe_prize(correct_answers)
                    print(f"Guaranteed Winnings: ₹{total_prize:,}")
                break
            else:
                print("\nInvalid input! Enter 1-4, L, P or Q.")

        # WALK AWAY

        if game_quit:
            break
        # TIME OUT
        if answer is None:
            print("\nGAME OVER! Time limit exceeded.")
            break
        # WRONG ANSWER
        if answer in ["1", "2", "3", "4"]:
            if int(answer) != question[5]:
                break
            
    # ALL QUESTIONS COMPLETED

    if correct_answers == total_questions:
        total_prize = prizes[-1]
        print("\nINCREDIBLE! YOU ARE A MILLIONAIRE!")
    elif not game_quit:
        print("\nGAME OVER!")
    # FINAL SCOREBOARD
    scoreboard(total_questions, correct_answers, wrong_answers, skipped_questions, total_prize)

# ---------------- REPLAY OPTION ----------------
while True:
    play_game()
    print("\nDo you want to play again?")
    choice = input("Enter Y for Yes or N for No: ").strip().upper()
    if choice == "Y":
        print("\nStarting a new game...")
    else:
        print("\nThank you for playing!")
        print("See you again!")
        break
