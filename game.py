# NOTE:
# This solution follows Google ADK's agent–tool–state design pattern.
# - The main loop acts as the Agent
# - Core logic is encapsulated in explicit tools (functions)
# - Game state is persisted and mutated via tools
# The logic is kept framework-agnostic for clarity and can be
# directly wrapped inside a Google ADK Agent if required.
# Simple conversational game referee
# Built for upliance.ai assignment
# Focus: correctness, state handling, and clarity

import random

# ----------------------------
# Tool: Validate user move
# ----------------------------
def validate_move(move, state):
    valid_moves = ["rock", "paper", "scissors", "bomb"]

    if move not in valid_moves:
        return False, "Invalid move. Valid moves are rock, paper, scissors, bomb."

    if move == "bomb" and state["user_bomb_used"]:
        return False, "You have already used your bomb."

    return True, "Valid move"


# ----------------------------
# Tool: Resolve round outcome
# ----------------------------
def resolve_round(user_move, state):
    bot_moves = ["rock", "paper", "scissors"]
    if not state["bot_bomb_used"]:
        bot_moves.append("bomb")

    bot_move = random.choice(bot_moves)

    # Track bomb usage
    if user_move == "bomb":
        state["user_bomb_used"] = True
    if bot_move == "bomb":
        state["bot_bomb_used"] = True

    # Decide winner
    if user_move == bot_move:
        return "draw", bot_move

    if user_move == "bomb":
        return "user", bot_move

    if bot_move == "bomb":
        return "bot", bot_move

    win_rules = {
        "rock": "scissors",
        "paper": "rock",
        "scissors": "paper"
    }

    if win_rules[user_move] == bot_move:
        return "user", bot_move
    else:
        return "bot", bot_move


# ----------------------------
# Tool: Update game state
# ----------------------------
def update_game_state(winner, state):
    if winner == "user":
        state["user_score"] += 1
    elif winner == "bot":
        state["bot_score"] += 1

    state["round"] += 1

    if state["round"] > 3:
        state["game_over"] = True


# ----------------------------
# Main game loop (Agent)
# ----------------------------
def play_game():
    print("Welcome to Rock–Paper–Scissors–Plus!")
    print("Rules:")
    print("- Best of 3 rounds")
    print("- Moves: rock, paper, scissors, bomb")
    print("- Bomb can be used once")
    print("- Invalid input wastes the round\n")

    state = {
        "round": 1,
        "user_score": 0,
        "bot_score": 0,
        "user_bomb_used": False,
        "bot_bomb_used": False,
        "game_over": False
    }

    while not state["game_over"]:
        print(f"Round {state['round']}")
        user_move = input("Your move: ").strip().lower()

        valid, message = validate_move(user_move, state)
        if not valid:
            print(message)
            update_game_state("draw", state)
            print()
            continue

        winner, bot_move = resolve_round(user_move, state)
        update_game_state(winner, state)

        print(f"You played: {user_move}")
        print(f"Bot played: {bot_move}")

        if winner == "draw":
            print("Round result: Draw")
        elif winner == "user":
            print("Round result: You win this round")
        else:
            print("Round result: Bot wins this round")

        print(f"Score → You: {state['user_score']} | Bot: {state['bot_score']}\n")

    print("Game Over!")
    if state["user_score"] > state["bot_score"]:
        print("Final Result: You Win 🎉")
    elif state["bot_score"] > state["user_score"]:
        print("Final Result: Bot Wins 🤖")
    else:
        print("Final Result: Draw 🤝")


# Run the game
if __name__ == "__main__":
    play_game()
