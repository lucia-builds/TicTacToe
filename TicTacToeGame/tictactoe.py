import tkinter as tk
from tkinter import messagebox
import json
import os

class TicTacToeGame:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Tic Tac Toe")
        self.root.geometry("500x600")
        self.root.configure(bg='#1a1a2e')
        
        # Game state
        self.board = [None] * 9
        self.current_player = 'X'
        self.winner = None
        self.winning_line = []
        
        # Load scores from file
        self.scores = self.load_scores()
        
        # Colors
        self.colors = {
            'bg': '#1a1a2e',
            'primary': '#16213e',
            'accent': '#0f3460',
            'x_color': '#4fc3f7',
            'o_color': '#ff5722',
            'text': '#ffffff',
            'secondary': '#b0bec5'
        }
        
        self.setup_ui()
        
    def load_scores(self):
        """Load scores from JSON file"""
        if os.path.exists('tictactoe_scores.json'):
            try:
                with open('tictactoe_scores.json', 'r') as f:
                    return json.load(f)
            except:
                pass
        return {'X': 0, 'O': 0, 'ties': 0}
    
    def save_scores(self):
        """Save scores to JSON file"""
        try:
            with open('tictactoe_scores.json', 'w') as f:
                json.dump(self.scores, f)
        except:
            pass
    
    def setup_ui(self):
        """Setup the user interface"""
        # Title
        title_frame = tk.Frame(self.root, bg=self.colors['bg'])
        title_frame.pack(pady=20)
        
        title_label = tk.Label(
            title_frame,
            text="TIC TAC TOE",
            font=('Arial', 32, 'bold'),
            fg=self.colors['text'],
            bg=self.colors['bg']
        )
        title_label.pack()
        
        # Status label
        self.status_label = tk.Label(
            title_frame,
            text="X's Turn",
            font=('Arial', 16),
            fg=self.colors['secondary'],
            bg=self.colors['bg']
        )
        self.status_label.pack(pady=(10, 0))
        
        # Scoreboard
        score_frame = tk.Frame(self.root, bg=self.colors['bg'])
        score_frame.pack(pady=20)
        
        # Player X score
        x_frame = tk.Frame(score_frame, bg=self.colors['primary'], relief='raised', bd=2)
        x_frame.grid(row=0, column=0, padx=10, sticky='ew')
        
        tk.Label(x_frame, text="Player X", font=('Arial', 12), 
                fg=self.colors['x_color'], bg=self.colors['primary']).pack(pady=5)
        self.x_score_label = tk.Label(x_frame, text=str(self.scores['X']), 
                                     font=('Arial', 20, 'bold'),
                                     fg=self.colors['text'], bg=self.colors['primary'])
        self.x_score_label.pack(pady=5)
        
        # Ties score
        tie_frame = tk.Frame(score_frame, bg=self.colors['accent'], relief='raised', bd=2)
        tie_frame.grid(row=0, column=1, padx=10, sticky='ew')
        
        tk.Label(tie_frame, text="Ties", font=('Arial', 12),
                fg=self.colors['secondary'], bg=self.colors['accent']).pack(pady=5)
        self.tie_score_label = tk.Label(tie_frame, text=str(self.scores['ties']),
                                       font=('Arial', 20, 'bold'),
                                       fg=self.colors['text'], bg=self.colors['accent'])
        self.tie_score_label.pack(pady=5)
        
        # Player O score
        o_frame = tk.Frame(score_frame, bg=self.colors['primary'], relief='raised', bd=2)
        o_frame.grid(row=0, column=2, padx=10, sticky='ew')
        
        tk.Label(o_frame, text="Player O", font=('Arial', 12),
                fg=self.colors['o_color'], bg=self.colors['primary']).pack(pady=5)
        self.o_score_label = tk.Label(o_frame, text=str(self.scores['O']),
                                     font=('Arial', 20, 'bold'),
                                     fg=self.colors['text'], bg=self.colors['primary'])
        self.o_score_label.pack(pady=5)
        
        # Configure grid weights
        score_frame.grid_columnconfigure(0, weight=1)
        score_frame.grid_columnconfigure(1, weight=1)
        score_frame.grid_columnconfigure(2, weight=1)
        
        # Game board
        board_frame = tk.Frame(self.root, bg=self.colors['bg'])
        board_frame.pack(pady=20)
        
        self.buttons = []
        for i in range(9):
            row, col = divmod(i, 3)
            btn = tk.Button(
                board_frame,
                text="",
                font=('Arial', 24, 'bold'),
                width=4,
                height=2,
                bg=self.colors['primary'],
                fg=self.colors['text'],
                activebackground=self.colors['accent'],
                relief='raised',
                bd=3,
                command=lambda idx=i: self.make_move(idx)
            )
            btn.grid(row=row, column=col, padx=2, pady=2)
            self.buttons.append(btn)
        
        # Control buttons
        control_frame = tk.Frame(self.root, bg=self.colors['bg'])
        control_frame.pack(pady=30)
        
        new_game_btn = tk.Button(
            control_frame,
            text="New Game",
            font=('Arial', 14, 'bold'),
            bg='#4caf50',
            fg='white',
            activebackground='#45a049',
            padx=20,
            pady=10,
            relief='raised',
            bd=2,
            command=self.new_game
        )
        new_game_btn.grid(row=0, column=0, padx=10)
        
        reset_scores_btn = tk.Button(
            control_frame,
            text="Reset Scores",
            font=('Arial', 14, 'bold'),
            bg='#f44336',
            fg='white',
            activebackground='#d32f2f',
            padx=20,
            pady=10,
            relief='raised',
            bd=2,
            command=self.reset_scores
        )
        reset_scores_btn.grid(row=0, column=1, padx=10)
    
    def make_move(self, index):
        """Handle a move on the board"""
        if self.board[index] is not None or self.winner:
            return
        
        self.board[index] = self.current_player
        
        # Update button
        color = self.colors['x_color'] if self.current_player == 'X' else self.colors['o_color']
        self.buttons[index].config(text=self.current_player, fg=color)
        
        # Check for winner
        winner_info = self.check_winner()
        if winner_info:
            self.winner = winner_info['winner']
            self.winning_line = winner_info['line']
            self.highlight_winning_line()
            self.update_scores()
            self.show_game_result()
        elif all(cell is not None for cell in self.board):
            self.winner = 'tie'
            self.update_scores()
            self.show_game_result()
        else:
            # Switch player
            self.current_player = 'O' if self.current_player == 'X' else 'X'
            self.update_status()
    
    def check_winner(self):
        """Check if there's a winner"""
        winning_combinations = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
            [0, 4, 8], [2, 4, 6]              # diagonals
        ]
        
        for combination in winning_combinations:
            a, b, c = combination
            if (self.board[a] and 
                self.board[a] == self.board[b] == self.board[c]):
                return {'winner': self.board[a], 'line': combination}
        
        return None
    
    def highlight_winning_line(self):
        """Highlight the winning combination"""
        for index in self.winning_line:
            self.buttons[index].config(bg='#4caf50')
    
    def update_scores(self):
        """Update the scores"""
        if self.winner == 'tie':
            self.scores['ties'] += 1
        else:
            self.scores[self.winner] += 1
        
        # Update score labels
        self.x_score_label.config(text=str(self.scores['X']))
        self.o_score_label.config(text=str(self.scores['O']))
        self.tie_score_label.config(text=str(self.scores['ties']))
        
        # Save scores
        self.save_scores()
    
    def update_status(self):
        """Update the status label"""
        if self.winner == 'tie':
            self.status_label.config(text="It's a Tie!")
        elif self.winner:
            self.status_label.config(text=f"{self.winner} Wins!")
        else:
            self.status_label.config(text=f"{self.current_player}'s Turn")
    
    def show_game_result(self):
        """Show game result in a message box"""
        if self.winner == 'tie':
            message = "It's a tie!"
        else:
            message = f"Player {self.winner} wins!"
        
        messagebox.showinfo("Game Over", message)
        self.update_status()
    
    def new_game(self):
        """Start a new game"""
        self.board = [None] * 9
        self.current_player = 'X'
        self.winner = None
        self.winning_line = []
        
        # Reset buttons
        for btn in self.buttons:
            btn.config(text="", fg=self.colors['text'], bg=self.colors['primary'])
        
        self.update_status()
    
    def reset_scores(self):
        """Reset all scores"""
        if messagebox.askyesno("Reset Scores", "Are you sure you want to reset all scores?"):
            self.scores = {'X': 0, 'O': 0, 'ties': 0}
            self.x_score_label.config(text="0")
            self.o_score_label.config(text="0")
            self.tie_score_label.config(text="0")
            self.save_scores()
    
    def run(self):
        """Start the game"""
        self.root.mainloop()

def main():
    """Main function to run the game"""
    game = TicTacToeGame()
    game.run()

if __name__ == "__main__":
    main()