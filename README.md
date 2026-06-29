```markdown
# Blackjack ♠️♥️♣️♦️

A Python implementation of the classic **Blackjack card game**, where you play against the computer dealer.  
This project is part of the **100 Days of Code: The Complete Python Pro Bootcamp**.

---

## 📖 Overview
Blackjack (also known as 21) is a popular card game where the goal is to beat the dealer by having a hand value closest to 21 without going over.  
This program lets you play interactively in the terminal, handling card dealing, scoring, and win/lose conditions.

---

## ⚙️ Features
- Deal random cards to both player and computer.
- Handle Blackjack (Ace + 10) as a special win condition.
- Adjust Ace value (11 → 1) when needed to prevent busting.
- Computer dealer logic: draws until reaching at least 17.
- Interactive prompts for the player to hit (`y`) or stand (`n`).
- ASCII art logo displayed at the start of each game.

---

## 🚀 Usage
Run the program in your terminal or IDE:

```bash
blackjack.py
```

You’ll be prompted to:
1. Decide whether to play Blackjack (`y/n`).
2. View your cards and score.
3. Choose to draw another card or pass.
4. See the computer’s final hand and the game result.

---

## 🛠️ Example Run
```
Do you want to play Blackjack y/n: y

Your cards: [10, 11], current score: 21
Computer's first card: 7
Type 'y' to get another card, 'n' to pass: n

----- Final Result -----
Your final hand: [10, 11], final score: 21
Computer's final hand: [7, 10, 4], final score: 21
Draw
```

---

## 📂 Project Structure
```
Blackjack/
│
├── blackjack.py         # Game logic
├── blackjack_art.py # ASCII logo art
└── README.md       # Documentation
```

---

## 📝 Notes
- Aces are treated as 11 but converted to 1 if the hand goes over 21.
- Blackjack (Ace + 10) is represented by a score of `0` internally.
- The screen is cleared between rounds using `print("\n"*100)`.

---
