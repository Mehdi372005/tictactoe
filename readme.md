# Tic-Tac-Toe AI

## Overview

An intelligent Tic-Tac-Toe game developed in Python as part of Harvard's CS50 Introduction to Artificial Intelligence with Python.

The project uses the Minimax algorithm to evaluate possible moves and make optimal decisions against a human player.

## Features

- Interactive graphical interface using Pygame.
- Human vs. AI gameplay.
- Optimal decision-making using Minimax.
- Automatic winner and draw detection.
- Ability to play as either X or O.

## Technologies

- Python
- Pygame
- Minimax Algorithm
- Recursive Search

## Installation

Install the required dependency:

```bash
pip install pygame
```

Run the game:

```bash
python runner.py
```

## How It Works

The AI explores possible future game states using recursive search. The Minimax algorithm evaluates each possible outcome:

- `+1`: X wins.
- `-1`: O wins.
- `0`: Draw.

The algorithm selects the optimal move by maximizing or minimizing the expected outcome.

## What I Learned

Through this project, I developed my understanding of:

- Artificial intelligence and adversarial search.
- Recursive algorithms.
- Game state evaluation.
- Optimal decision-making.
- Python data structures.

## Author

Mehdi Aouadi

Computer Science Student at TU Dortmund University.

