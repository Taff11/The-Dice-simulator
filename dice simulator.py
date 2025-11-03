import random
import time

class DiceGame:
    def __init__(self):
        self.min_val = 1
        self.max_val = 6
        self.total_rolls = 0
        self.high_score = 0
    
    def display_welcome(self):
        print("🎲" * 30)
        print("            WELCOME TO THE DICE ROLLER!")
        print("🎲" * 30)
        print( )
    
    def roll_dice(self, num_dice=2):
        rolls = [random.randint(self.min_val, self.max_val) for _ in range(num_dice)]
        total = sum(rolls)
        
        # Animation effect
        print("Rolling", end="")
        for _ in range(3):
            time.sleep(0.3)
            print(".", end="", flush=True)
        print()
        
        return rolls, total
    
    def play_game(self):
        self.display_welcome()
        
        while True:
            try:
                num_dice = int(input("How many dice would you like to roll? (1-5): "))
                if num_dice < 1 or num_dice > 5:
                    print("Please enter a number between 1 and 5!")
                    continue
            except ValueError:
                print("Please enter a valid number!")
                continue
            
            rolls, total = self.roll_dice(num_dice)
            self.total_rolls += 1
            
            # Display results creatively
            print("\n" + "═" * 40)
            print("🎯 RESULTS:")
            for i, roll in enumerate(rolls, 1):
                print(f"   Dice {i}: [{roll}]")
            print(f"   TOTAL: {total} points!")
            print("═" * 40)
            
            # Track high score
            if total > self.high_score:
                self.high_score = total
                print("🏆 NEW HIGH SCORE! 🏆")
            
            print(f"\n📊 Stats: Total rolls: {self.total_rolls} | High score: {self.high_score}")
            
            # Continue playing?
            play_again = input("\nRoll again? (y/n): ").lower()
            if play_again not in ['y', 'yes']:
                print(f"\nThanks for playing! Final stats:")
                print(f"Total rolls: {self.total_rolls} | High score: {self.high_score}")
                print("🎲 Come back soon! 🎲")
                break

# Run the game
if __name__ == "__main__":
    game = DiceGame()
    game.play_game( )