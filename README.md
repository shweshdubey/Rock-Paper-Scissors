# 🪨 Rock Paper Scissors Game

A simple **Rock Paper Scissors** game built with Python. The player competes against the computer, with the computer randomly selecting Rock, Paper, or Scissors.

This project was created as a beginner Python project to practice **loops, conditional statements, user input, lists, dictionaries, the `random` module, and basic game logic**.

## 🎮 Features

* 🪨 Rock, 📄 Paper, and ✂️ Scissors
* 🤖 Computer makes a random choice
* 🏆 Tracks player wins
* 🤖 Tracks computer wins
* 🤝 Detects draws
* ❌ Handles invalid input
* 🚪 `Q` option to quit the game
* 😀 Emoji-based game display

## 🛠️ Technologies Used

* **Python 3**
* **Random module**
* Python Lists
* Python Dictionaries
* `while` loops
* `if / elif / else` statements
* User input

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/your-username/rock-paper-scissors.git
```

### 2. Open the project folder

```bash
cd rock-paper-scissors
```

### 3. Run the Python file

```bash
python main.py
```

## 🎯 How to Play

When the game starts, enter:

```text
rock
paper
scissors
```

To quit:

```text
q
```

### Winning Rules

| Your Choice | Beats       |
| ----------- | ----------- |
| 🪨 Rock     | ✂️ Scissors |
| 📄 Paper    | 🪨 Rock     |
| ✂️ Scissors | 📄 Paper    |

If both players choose the same option, the round is a **draw**.

## 💻 Example

```text
Type rock/paper/scissors or Q to Quit: rock
Computer picked Scissors ✂️
You won! 🎉

Type rock/paper/scissors or Q to Quit: paper
Computer picked Scissors ✂️
You lost! 😢

Type rock/paper/scissors or Q to Quit: rock
Computer picked Rock 🪨
DRAW! 🤝

Type rock/paper/scissors or Q to Quit: q

You won 1 times. 🏆
The computer won 1 times. 🤖
Fine, Goodbye! 👋
```

## 📚 Concepts Practiced

This project helped me practice:

* Taking input from users with `input()`
* Converting input using `.lower()`
* Using lists to store options
* Using dictionaries to map choices to emojis
* Generating random values with the `random` module
* Using `while` loops
* Using conditional logic
* Tracking scores with variables
* Handling invalid input
* Building a simple command-line game

## 🚀 Future Improvements

Possible improvements for future versions:

* Add a **best-of-3 / best-of-5** mode
* Add difficulty levels
* Add a graphical user interface (GUI)
* Add match history
* Add player names
* Add more detailed statistics

## 👨‍💻 Author

**Shwesh Dubey**

This is one of my beginner Python projects while learning Python and improving my programming fundamentals.
