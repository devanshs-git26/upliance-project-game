# Rock–Paper–Scissors–Plus Game Referee

## Overview
This project implements a simple conversational AI referee for a
best-of-3 Rock–Paper–Scissors–Plus game. The focus is on correctness,
clear game flow, and explicit state handling rather than UI polish.

## State Model
The game uses a single state object to track:
- Current round number
- User and bot scores
- Bomb usage for both players
- Game completion status

This ensures the game ends automatically after three rounds and
prevents illegal actions like reusing the bomb.

## Agent and Tool Design
The agent handles user interaction and delegates logic to tools:
- Move validation
- Round resolution
- State updates

This separation avoids storing logic only in prompts and mirrors
real-world agent architectures.

## Game Flow
1. Rules are explained to the user
2. User is prompted for a move
3. Input is validated
4. Round outcome is decided
5. State is updated
6. Game ends automatically after three rounds

## Trade-offs
The bot’s move selection is intentionally simple to prioritize
clarity and correctness of game rules.

## Future Improvements
- Better conversational UX
- Multi-game sessions
- Improved intent understanding
