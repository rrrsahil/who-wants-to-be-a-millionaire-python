# 🏆 Who Wants to Be a Millionaire? – Streamlit Web Edition

An interactive **Millionaire Quiz Game** built with Python and Streamlit, inspired by the classic television quiz show *Who Wants to Be a Millionaire?* Play through 11 randomized multiple-choice questions, use lifelines strategically, beat the 30-second countdown timer, and aim for the virtual jackpot of **₹10,00,000**.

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
- [License](#-license)
- [Author](#-author)

## 📌 Overview

This project separates clean, reusable Python game logic (`who_wants_to_be_a_millionaire.py`) from a responsive Streamlit web interface (`app.py`).

At the start of each game, the 11 questions are randomly shuffled. Each question presents four options (`A`, `B`, `C`, `D`) with a **30-second** non-blocking countdown timer. Players can use **50:50**, **Ask the Audience**, or **Walk Away** at any time before submitting an answer.

## ✨ Features

- 🎲 **Random Question Order:** Questions are shuffled at the start of every game.
- ⏱️ **Non-Blocking 30-Second Timer:** Live 1-second countdown bar powered by Streamlit fragments (`@st.fragment(run_every=1)`).
- 💰 **Interactive Prize Ladder:** Highlights the current question, completed levels, and safe levels.
- 🛟 **50:50 Lifeline:** Eliminates two randomly selected incorrect options once per game.
- 📊 **Ask the Audience:** Displays a horizontal bar chart of simulated audience percentages totaling 100% once per game.
- 🔐 **Safe Prize Levels:** Guarantees winnings after completing Question 5 (`₹10,000`) and Question 10 (`₹3,20,000`).
- 🚶 **Walk Away:** End the game voluntarily at any time and collect your guaranteed winnings.
- 📋 **Final Scoreboard & Victory Screen:** Displays total questions, correct answers, wrong answers, skipped questions, safe level achieved, and total winnings, with one-click **Play Again**.

## 🎮 Game Rules

1. The game contains 11 multiple-choice questions, each with four options (`A`, `B`, `C`, `D`).
2. You have 30 seconds to answer each question.
3. A correct answer awards the current prize level and unlocks **Continue** to the next question.
4. A wrong answer or timeout ends the game, awarding the guaranteed prize from the last safe level reached.
5. You can click **Walk Away** at any time during an active question.
6. Each lifeline (**50:50** and **Ask the Audience**) can be used once per game.
7. Answer all 11 questions correctly to win **₹10,00,000**.

## 🛟 Available Lifelines

### 1. 50:50
- Removes two incorrect options while always preserving the correct answer.
- Usable once per game.

### 2. Ask the Audience
- Generates simulated audience vote percentages totaling 100%, where the correct option receives a randomly generated share between 45% and 75%.
- Displayed as a horizontal bar chart highlighting the highest-voted option.
- Usable once per game.

### 3. Walk Away
- Lets you exit the game voluntarily and collect your guaranteed winnings.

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

| Safe Level | Guaranteed Prize |
|---|---:|
| Question 5 | ₹10,000 |
| Question 10 | ₹3,20,000 |

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core game logic and state management |
| Streamlit | Interactive web UI and non-blocking fragment timer |
| Altair & Pandas | Ask the Audience horizontal bar chart |

## 📂 Project Structure

```text
who-wants-to-be-a-millionaire-python/
│
├── who_wants_to_be_a_millionaire.py  # Game logic
├── app.py                            # Streamlit web UI
├── requirements.txt                  # Python dependencies
├── README.md                         # Project documentation
├── LICENSE                           # MIT License
└── .streamlit/
    └── config.toml                   # Dark quiz-show theme
```

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/rrrsahil/who-wants-to-be-a-millionaire-python.git
cd who-wants-to-be-a-millionaire-python
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Streamlit App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501` and is ready for deployment on Streamlit Community Cloud.

## 🕹️ How to Play

1. Click **Start Game** on the welcome screen.
2. Read the question and click one of the four options (**A**, **B**, **C**, or **D**) before the 30-second timer runs out.
3. Optionally use **50:50**, **Ask the Audience**, or **Walk Away** before locking in an answer.
4. After a correct answer, click **Continue** to advance up the prize ladder.
5. View your **Final Scoreboard** at the end of the game and click **Play Again** to start a new shuffled run.

## 📄 License

This project is licensed under the [MIT License](LICENSE).

## 👨‍💻 Author

**Alok Pandit**

GitHub: [@rrrsahil](https://github.com/rrrsahil)
