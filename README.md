# 🏆 Who Wants to Be a Millionaire? – Python Terminal Edition

A Python-based **Millionaire Quiz Game** inspired by the popular television quiz show *Who Wants to Be a Millionaire?* Play through 11 multiple-choice questions, use lifelines strategically, beat the 30-second timer, and aim to win the virtual jackpot of **₹10,00,000**.

## 📑 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Game Rules](#-game-rules)
- [Lifelines](#-lifelines)
- [Prize Money](#-prize-money)
- [Safe Levels](#-safe-levels)
- [Technologies Used](#-technologies-used)
- [Project Structure](#-project-structure)
- [Installation and Setup](#-installation-and-setup)
- [How to Play](#-how-to-play)
- [Future Improvements](#-future-improvements)
- [License](#-license)
- [Author](#-author)

## 📌 Overview

This project is an interactive command-line quiz game developed using Python.

The computer randomly selects the order of 11 questions. Each question has four multiple-choice options, and the player must select the correct answer within **30 seconds**.

Players can use two special lifelines:

- **50:50:** Removes two incorrect options.
- **Ask the Audience:** Displays simulated audience poll percentages.

Players can also walk away from the game and secure their guaranteed winnings based on the safe levels they have reached.

Answer all 11 questions correctly to win the virtual jackpot of **₹10,00,000**.

## ✨ Features

- 🎲 **Random Question Order:** Questions are shuffled at the beginning of every game.
- ⏱️ **30-Second Timer:** Each question has a time limit of 30 seconds.
- 💰 **Prize Money System:** Progressively increasing rewards from ₹1,000 to ₹10,00,000.
- 🛟 **50:50 Lifeline:** Eliminates two randomly selected incorrect options.
- 📊 **Ask the Audience:** Generates simulated audience voting percentages.
- 🔐 **Safe Prize Levels:** Guarantees winnings after completing question 5 and question 10.
- 🚶 **Walk Away Option:** Allows players to leave the game and retain their guaranteed prize.
- ❌ **Game Over Mechanism:** A wrong answer or timeout ends the current game.
- 📋 **Final Scoreboard:** Displays total questions, correct answers, wrong answers, skipped questions, and total winnings.
- 🔄 **Replay Option:** Start a new game without restarting the Python program.

## 🎮 Game Rules

1. The game contains 11 multiple-choice questions.
2. Each question has four options.
3. You must enter your answer using `1`, `2`, `3`, or `4`.
4. You have 30 seconds to answer each question.
5. A correct answer increases your prize money.
6. A wrong answer ends the game, and you receive the guaranteed prize from the last safe level reached.
7. If the timer expires, the game ends.
8. You can walk away anytime by entering `Q`.
9. Each lifeline can be used only once per game.
10. Answer all 11 questions correctly to win ₹10,00,000.

## 🛟 Available Lifelines

### 1. 50:50 Lifeline (`L`)

- Removes two incorrect options.
- Leaves the correct answer and one incorrect option.
- Can be used only once per game.

### 2. Ask the Audience (`P`)

- Generates simulated audience poll results.
- Displays percentage votes for all four options.
- The correct answer receives a randomly generated percentage between 45% and 75%.
- Can be used only once per game.

**Note:** The audience poll is simulated using Python's `random` module. It does not represent real audience responses.

### 3. Walk Away (`Q`)

- Allows you to quit the current game voluntarily.
- You retain the guaranteed winnings from the last safe level reached.

## 💰 Prize Money

| Question | Prize Money |
|---|---:|
| 1 | ₹1,000 |
| 2 | ₹2,000 |
| 3 | ₹3,000 |
| 4 | ₹5,000 |
| 5 | ₹10,000 |
| 6 | ₹20,000 |
| 7 | ₹40,000 |
| 8 | ₹80,000 |
| 9 | ₹1,60,000 |
| 10 | ₹3,20,000 |
| 11 | ₹10,00,000 |

## 🔐 Safe Levels

The game has two guaranteed prize levels:

| Safe Level | Guaranteed Prize |
|---|---:|
| Question 5 | ₹10,000 |
| Question 10 | ₹3,20,000 |

Once a safe level is reached, your guaranteed winnings will not fall below that amount if you subsequently answer incorrectly or choose to walk away.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core game logic and implementation |
| `random` module | Random question order, 50:50 selection, and audience poll simulation |
| `time` module | Question countdown and time-limit management |
| `msvcrt` module | Non-blocking keyboard input on Windows |

## 📂 Project Structure

```text
who-wants-to-be-a-millionaire-python/
│
├── who_wants_to_be_a_millionaire.py  # Main Python game
├── README.md                         # Project documentation
└── LICENSE                           # MIT License
```

## 🚀 Installation and Setup

### Prerequisites

- Python 3.x installed on your system.
- Windows operating system (required by the current `msvcrt` implementation).
- Git installed (optional, for cloning the repository).

### 1. Clone the Repository

```bash
git clone https://github.com/rrrsahil/who-wants-to-be-a-millionaire-python.git
```

### 2. Navigate to the Project Directory

```bash
cd who-wants-to-be-a-millionaire-python
```

### 3. Run the Game

```bash
python who_wants_to_be_a_millionaire.py
```

**Note:** This implementation uses Python's built-in modules, so no external packages are required.

## 🕹️ How to Play

1. Run the Python script in your terminal.
2. Read the question and available options.
3. Enter `1`, `2`, `3`, or `4` to select your answer.
4. Enter `L` to activate the 50:50 lifeline.
5. Enter `P` to activate Ask the Audience.
6. Enter `Q` to walk away with your guaranteed winnings.
7. Answer correctly before the 30-second timer expires.
8. Complete all 11 questions to win the ₹10,00,000 jackpot.
9. After the game, enter `Y` to play again or `N` to exit.

## 🔮 Future Improvements

- Add more questions across different categories.
- Introduce Easy, Medium, and Hard difficulty levels.
- Add a high-score leaderboard.
- Store player scores using JSON or SQLite.
- Add sound effects and terminal animations.
- Support cross-platform keyboard input for Windows, Linux, and macOS.
- Add a graphical user interface using Tkinter or Streamlit.

## 📄 License

This project is licensed under the [MIT License](LICENSE).

## 👨‍💻 Author

**Alok Pandit**

GitHub: [@rrrsahil](https://github.com/rrrsahil)

---

If you find this project useful, consider giving it a ⭐ on GitHub!