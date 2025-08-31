"""
Rock–Paper–Scissors Game 🎮

This is a simple Python game where the player competes against the computer. 
The computer randomly chooses Rock, Paper, or Scissors. 
The player enters their choice, and the game decides the winner.

How to Play:
1. Run the program.
2. Choose from the menu:
   - 1 → Play a round
   - 2 → Show scoreboard
   - 3 → Exit the game
3. When playing, enter R, P, or S (or the full word like 'rock', 'paper', 'scissors').
4. The game keeps track of wins, losses, ties, and your high score until you exit.
"""


import random
from dataclasses import dataclass

# --- Game Setup ---
# Available choices for the game
CHOICES = ("rock", "paper", "scissors")
# Dictionary showing which choice beats which
BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}


# --- Score Tracking ---
@dataclass
class Score:
    """Keeps track of the player's performance."""
    wins: int = 0
    losses: int = 0
    ties: int = 0
    rounds: int = 0
    high_score: int = 0   # Tracks best wins in a session

    def record(self, result: str):
        """Update score based on round result."""
        if result == "player":
            self.wins += 1
            # Update high score
            if self.wins > self.high_score:
                self.high_score = self.wins
        elif result == "computer":
            self.losses += 1
        elif result == "tie":
            self.ties += 1
        self.rounds += 1


# Show welcome message and rules
def print_welcome():
    """Show the game title and rules at the start."""
    print("=" * 40)
    print(" ROCK • PAPER • SCISSORS ".center(40))
    print("=" * 40)
    print("Rules:")
    print(" Rock beats Scissors")
    print(" Paper beats Rock")
    print(" Scissors beat Paper")
    print("\nEnter R, P, or S (or the full word). Type 'menu' to return.\n")


def menu() -> str:
    """Display the main menu and return the player's choice."""
    print("\n--- Main Menu ---")
    print("1) Play a round")
    print("2) Show scoreboard")
    print("3) Exit")
    return input("Choose an option (1-3): ").strip()


def get_player_choice():
    """Ask the player for their move. Handles invalid inputs."""
    while True:
        raw = input("Your move [R]ock, [P]aper, [S]cissors (or 'menu'): ").strip().lower()
        if raw in {"menu", "m"}:
            return None
        # Allow both short forms (r, p, s) and full words
        mapping = {
            "r": "rock", "p": "paper", "s": "scissors",
            "rock": "rock", "paper": "paper",
            "scissor": "scissors", "scissors": "scissors"
        }
        if raw in mapping:
            return mapping[raw]
        print("❌ Invalid input. Please type R, P, S, or 'menu'.")


def get_computer_choice():
    """Computer picks a random move."""
    return random.choice(CHOICES)


def decide_winner(player: str, computer: str) -> str:
    """Decide the winner of the round."""
    if player == computer:
        return "tie"
    if BEATS[player] == computer:
        return "player"
    return "computer"


def show_score(score: Score):
    """Display the current scoreboard."""
    print("\n📊 Scoreboard")
    print(f"Rounds: {score.rounds} | Wins: {score.wins} | Losses: {score.losses} | Ties: {score.ties}")
    print(f"🏆 High Score (most wins in a session): {score.high_score}")


def play_round(score: Score):
    """Play one round of Rock–Paper–Scissors."""
    player = get_player_choice()
    if player is None:  # User typed 'menu'
        print("↩️  Back to menu.")
        return
    computer = get_computer_choice()
    print(f"You chose: {player.capitalize()}  |  Computer chose: {computer.capitalize()}")
    result = decide_winner(player, computer)

    # Announce result
    if result == "tie":
        print("🤝 It's a tie!")
    elif result == "player":
        print("✅ You win this round!")
    else:
        print("💻 Computer wins this round.")
    # Update the scoreboard
    score.record(result)
    

# --- Main Program Loop ---
def main():
    """Main game loop."""
    random.seed() # initialize random number generator
    print_welcome()
    score = Score()

    while True:
        choice = menu()
        if choice == "1":
            play_round(score)
        elif choice == "2":
            show_score(score)
        elif choice == "3":
            print("Thanks for playing! Goodbye 👋")
            break
        else:
            print("❌ Please choose a number 1-3.")


# Only run the game if this file is opened directly.
if __name__ == "__main__":
    main()
