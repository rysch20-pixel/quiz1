import tkinter as tk
from tkinter import messagebox

class TicTacToeGUI:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Tic Tac Toe")
        self.turn = "X"
        self.buttons = []
        self.board = [" " for _ in range(9)]
        
        for i in range(9):
            btn = tk.Button(self.window, text=" ", font=("Arial", 20), width=5, height=2,
                            command=lambda index=i: self.on_click(index))
            btn.grid(row=i//3, column=i%3) 
            self.buttons.append(btn)
            
        self.window.mainloop()

    def on_click(self, index):
        if self.board[index] == " ":
            self.board[index] = self.turn
            self.buttons[index].config(text=self.turn, state="disabled")
            
            if self.check_winner():
                messagebox.showinfo("Game Over", f"Player {self.turn} wins!")
                self.window.quit()
            elif " " not in self.board:
                messagebox.showinfo("Game Over", "It's a Draw!")
                self.window.quit()
            
            self.turn = "O" if self.turn == "X" else "X"

    def check_winner(self):
        win_conditions = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),
            (0, 3, 6), (1, 4, 7), (2, 5, 8),
            (0, 4, 8), (2, 4, 6)
        ]
        for a, b, c in win_conditions:
            if self.board[a] == self.board[b] == self.board[c] == self.turn:
                return True
        return False

if __name__ == "__main__":
    TicTacToeGUI()