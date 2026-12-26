# Who Wants to Be a Millionaire? – Game Logic Module

import random
import time

# ---------------- QUESTIONS ----------------

questions = [
    [
        "Who is Krishna?",
        "GOD",
        "Friend",
        "Creator",
        "Writer",
        1,
    ],
    [
        "What is the capital of India?",
        "Mumbai",
        "New Delhi",
        "Kolkata",
        "Chennai",
        2,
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
        1,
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
        3,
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
OPTION_LABELS = ["A", "B", "C", "D"]


def format_inr(amount):
    """Format an integer amount in Indian Rupee notation (e.g., ₹10,00,000)."""
    s = str(int(amount))
    if len(s) <= 3:
        return f"₹{s}"
    last_three = s[-3:]
    rest = s[:-3]
    groups = []
    while len(rest) > 2:
        groups.append(rest[-2:])
        rest = rest[:-2]
    if rest:
        groups.append(rest)
    return "₹" + ",".join(reversed(groups)) + "," + last_three


# ---------------- LIFELINES ----------------

def fifty_fifty(question):
    """Remove two randomly chosen incorrect option numbers (1-4)."""
    correct_answer = question[5]
    wrong_options = [1, 2, 3, 4]
    wrong_options.remove(correct_answer)
    return random.sample(wrong_options, 2)


def audience_poll(question):
    """Generate simulated audience poll percentages totaling 100%."""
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
    return percentages


# ---------------- SAFE PRIZE ----------------

def get_safe_prize(correct_answers):
    """Return the guaranteed safe-level prize for the given correct answer count."""
    prize = 0
    for level, amount in safe_levels.items():
        if correct_answers >= level:
            prize = amount
    return prize


# ---------------- GAME STATE & ACTIONS ----------------

def initialize_game():
    """Create and return a fresh game state dictionary with shuffled questions."""
    shuffled_questions = random.sample(questions, len(questions))
    return {
        "game_started": True,
        "game_over": False,
        "questions": shuffled_questions,
        "current_index": 0,
        "total_questions": len(shuffled_questions),
        "correct_answers": 0,
        "wrong_answers": 0,
        "skipped_questions": 0,
        "current_winnings": 0,
        "used_5050": False,
        "used_poll": False,
        "removed_options": [],
        "poll_results": None,
        "deadline": time.time() + TIME_LIMIT,
        "awaiting_continue": False,
        "selected_option": None,
        "feedback": None,
        "outcome": None,
    }


def get_current_question(state):
    """Return the current question list or None if all questions are exhausted."""
    idx = state.get("current_index", 0)
    game_questions = state.get("questions", [])
    if 0 <= idx < len(game_questions):
        return game_questions[idx]
    return None


def get_available_options(state):
    """Return option metadata (number 1-4, label A-D, text, removed flag)."""
    question = get_current_question(state)
    if question is None:
        return []
    removed = set(state.get("removed_options", []))
    return [
        {
            "number": i,
            "label": OPTION_LABELS[i - 1],
            "text": question[i],
            "removed": i in removed,
        }
        for i in range(1, 5)
    ]


def get_current_prize(state):
    """Return the prize amount for the current question."""
    idx = state.get("current_index", 0)
    if 0 <= idx < len(prizes):
        return prizes[idx]
    return 0


def get_remaining_time(state, now=None):
    """Return remaining seconds for the current question (clamped to >= 0)."""
    if now is None:
        now = time.time()
    return max(0.0, state.get("deadline", now) - now)


def is_timed_out(state, now=None):
    """Return True if the current active question has exceeded its time limit."""
    if state.get("game_over") or state.get("awaiting_continue"):
        return False
    return get_remaining_time(state, now) <= 0


def activate_fifty_fifty(state):
    """Activate 50:50 lifeline once per game and return removed option numbers."""
    if state.get("game_over") or state.get("awaiting_continue"):
        return state.get("removed_options", [])
    if state.get("used_5050"):
        return state.get("removed_options", [])
    question = get_current_question(state)
    if question is None:
        return []
    removed = fifty_fifty(question)
    state["used_5050"] = True
    state["removed_options"] = removed
    return removed


def activate_audience_poll(state):
    """Activate Ask the Audience lifeline once per game and return percentages."""
    if state.get("game_over") or state.get("awaiting_continue"):
        return state.get("poll_results")
    if state.get("used_poll"):
        return state.get("poll_results")
    question = get_current_question(state)
    if question is None:
        return None
    percentages = audience_poll(question)
    state["used_poll"] = True
    state["poll_results"] = percentages
    return percentages


def submit_answer(state, option_number):
    """Validate and process an answer choice (1-4). Returns feedback dict."""
    if state.get("game_over") or state.get("awaiting_continue"):
        return state.get("feedback")
    question = get_current_question(state)
    if question is None:
        return None
    if option_number not in (1, 2, 3, 4):
        raise ValueError(f"Invalid option number: {option_number}")
    if option_number in state.get("removed_options", []):
        raise ValueError(f"Option {option_number} has been removed by 50:50.")

    state["selected_option"] = option_number
    correct_option = question[5]

    if option_number == correct_option:
        state["correct_answers"] += 1
        won_amount = prizes[state["current_index"]]
        state["current_winnings"] = won_amount
        question_num = state["current_index"] + 1
        safe_reached = safe_levels.get(question_num)

        if state["correct_answers"] == state["total_questions"]:
            state["current_winnings"] = prizes[-1]
            state["game_over"] = True
            state["outcome"] = "won"
            state["awaiting_continue"] = False
        else:
            state["awaiting_continue"] = True

        state["feedback"] = {
            "status": "correct",
            "selected": option_number,
            "correct_option": correct_option,
            "amount_won": won_amount,
            "safe_level": safe_reached,
        }
    else:
        state["wrong_answers"] += 1
        guaranteed = get_safe_prize(state["correct_answers"])
        state["current_winnings"] = guaranteed
        state["game_over"] = True
        state["outcome"] = "wrong_answer"
        state["awaiting_continue"] = False
        state["feedback"] = {
            "status": "wrong",
            "selected": option_number,
            "correct_option": correct_option,
            "guaranteed_winnings": guaranteed,
        }

    return state["feedback"]


def advance_question(state):
    """Advance to the next question and reset per-question timer/lifeline state."""
    if state.get("game_over") or not state.get("awaiting_continue"):
        return False
    state["current_index"] += 1
    state["removed_options"] = []
    state["poll_results"] = None
    state["selected_option"] = None
    state["feedback"] = None
    state["awaiting_continue"] = False
    state["deadline"] = time.time() + TIME_LIMIT
    return True


def process_timeout(state):
    """Handle question timeout exactly once. Ends the game."""
    if state.get("game_over") or state.get("awaiting_continue"):
        return state.get("feedback")
    question = get_current_question(state)
    correct_option = question[5] if question is not None else None
    state["skipped_questions"] += 1
    guaranteed = get_safe_prize(state["correct_answers"])
    state["current_winnings"] = guaranteed
    state["game_over"] = True
    state["outcome"] = "timeout"
    state["awaiting_continue"] = False
    state["feedback"] = {
        "status": "timeout",
        "correct_option": correct_option,
        "guaranteed_winnings": guaranteed,
    }
    return state["feedback"]


def process_walk_away(state):
    """Handle voluntary walk away. Preserves existing safe-prize calculation."""
    if state.get("game_over"):
        return state.get("feedback")
    guaranteed = get_safe_prize(state["correct_answers"])
    state["current_winnings"] = guaranteed
    state["game_over"] = True
    state["outcome"] = "walk_away"
    state["awaiting_continue"] = False
    state["feedback"] = {
        "status": "walk_away",
        "guaranteed_winnings": guaranteed,
    }
    return state["feedback"]


def calculate_scoreboard(state):
    """Return final scoreboard metrics for display."""
    return {
        "total_questions": state.get("total_questions", len(questions)),
        "correct_answers": state.get("correct_answers", 0),
        "wrong_answers": state.get("wrong_answers", 0),
        "skipped_questions": state.get("skipped_questions", 0),
        "total_winnings": state.get("current_winnings", 0),
        "safe_level_achieved": get_safe_prize(state.get("correct_answers", 0)),
        "outcome": state.get("outcome"),
    }


def get_game_status(state):
    """Return a summary dictionary of the current game state."""
    return {
        "game_started": state.get("game_started", False),
        "game_over": state.get("game_over", False),
        "awaiting_continue": state.get("awaiting_continue", False),
        "current_question_number": state.get("current_index", 0) + 1,
        "total_questions": state.get("total_questions", len(questions)),
        "current_prize": get_current_prize(state),
        "current_winnings": state.get("current_winnings", 0),
        "used_5050": state.get("used_5050", False),
        "used_poll": state.get("used_poll", False),
        "outcome": state.get("outcome"),
    }
