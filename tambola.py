"""
Tambola Game - A Bingo-like game for multiple players
"""
import random
from typing import Dict, List


class TambolaGame:
    """Manages the Tambola game logic and player interactions"""
    
    def __init__(self, player_count: int = 5, number_range: int = 20, winning_count: int = 5):
        """
        Initialize the Tambola game
        
        Args:
            player_count: Number of players in the game
            number_range: Maximum number in the range (1 to number_range)
            winning_count: Number of matches needed to win
        """
        self.player_count = player_count
        self.number_range = number_range
        self.winning_count = winning_count
        self.players: Dict[str, Dict] = {}
        self.numbers = list(range(1, number_range + 1))
        self.drawn_numbers: List[int] = []
    
    def get_player_ticket(self, player_number: int) -> List[int]:
        """
        Get unique ticket numbers from player input
        
        Args:
            player_number: The player number (for display purposes)
            
        Returns:
            List of unique ticket numbers selected by the player
        """
        name = input(f"\nEnter Name for Player {player_number}: ").strip()
        
        if not name:
            name = f"Player {player_number}"
        
        ticket = []
        print(f"Hi {name}! Pick {self.winning_count} unique numbers between 1 and {self.number_range}.")
        
        while len(ticket) < self.winning_count:
            try:
                choice = int(input(f"Pick number {len(ticket) + 1}: "))
                
                if choice < 1 or choice > self.number_range:
                    print(f"Keep it between 1 and {self.number_range}!")
                elif choice in ticket:
                    print("You already picked that one.")
                else:
                    ticket.append(choice)
                    
            except ValueError:
                print("Please enter a valid number.")
        
        return name, ticket
    
    def setup_players(self) -> None:
        """Setup all players and their tickets"""
        print("--- Welcome to Tambola ---\n")
        
        for i in range(1, self.player_count + 1):
            name, ticket = self.get_player_ticket(i)
            self.players[name] = {
                "ticket": ticket,
                "marked": []
            }
        
        self._display_tickets()
    
    def _display_tickets(self) -> None:
        """Display all players' tickets"""
        print("\n" + "=" * 40)
        print("FINAL TICKETS:")
        print("=" * 40)
        for name, data in self.players.items():
            print(f"{name}: {sorted(data['ticket'])}")
        print("=" * 40 + "\n")
    
    def process_drawn_number(self, number: int) -> bool:
        """
        Process a drawn number and check for winners
        
        Args:
            number: The drawn number
            
        Returns:
            True if there's a winner, False otherwise
        """
        print(f"--- NUMBER DRAWN: {number} ---")
        self.drawn_numbers.append(number)
        
        for name, data in self.players.items():
            if number in data['ticket']:
                data['marked'].append(number)
                print(f"✓ {name} matches {number}! Progress: {len(data['marked'])}/{self.winning_count}")
                
                if len(data['marked']) == self.winning_count:
                    print(f"\n{'!'*40}")
                    print(f"🎉 CONGRATULATIONS {name.upper()}, YOU WON! 🎉")
                    print(f"{'!'*40}\n")
                    return True
        
        return False
    
    def play(self) -> None:
        """Start and manage the game flow"""
        self.setup_players()
        random.shuffle(self.numbers)
        
        print("Let the game begin!\n")
        
        for num in self.numbers:
            input("Press Enter to draw the next number...")
            
            if self.process_drawn_number(num):
                break
        
        print("Game Over. Thanks for playing!")
    
    def display_stats(self) -> None:
        """Display final game statistics"""
        print("\n" + "=" * 40)
        print("FINAL STATISTICS:")
        print("=" * 40)
        for name, data in self.players.items():
            print(f"{name}: {len(data['marked'])}/{self.winning_count} matches")
        print("=" * 40 + "\n")


def main():
    """Main entry point for the Tambola game"""
    try:
        game = TambolaGame(player_count=5, number_range=20, winning_count=5)
        game.play()
        game.display_stats()
    except KeyboardInterrupt:
        print("\n\nGame interrupted. Thanks for playing!")
    except Exception as e:
        print(f"\nAn error occurred: {e}")


if __name__ == "__main__":
    main()
