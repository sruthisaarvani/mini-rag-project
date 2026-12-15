# Tic-Tac-Toe game
# Simple console implementation

import random

class TicTacToe:
    def __init__(self):
        # board is a list of 9 cells, indexed 0-8
        self.board = [" "] * 9
        self.current_player = "X"
        self.winner = None

    def print_board(self):
        b = self.board
        print("\n")
        print(f" {b[0]} | {b[1]} | {b[2]} ")
        print("---+---+---")
        print(f" {b[3]} | {b[4]} | {b[5]} ")
        print("---+---+---")
        print(f" {b[6]} | {b[7]} | {b[8]} ")
        print("\n")

    def make_move(self, position):
        if self.board[position] == " ":
            self.board[position] = self.current_player
            if self.check_winner():
                self.winner = self.current_player
            else:
                self.current_player = "O" if self.current_player == "X" else "X"
            return True
        else:
            return False

    def check_winner(self):
        b = self.board
        lines = [
            (0, 1, 2),
            (3, 4, 5),
            (6, 7, 8),
            (0, 3, 6),
            (1, 4, 7),
            (2, 5, 8),
            (0, 4, 8),
            (2, 4, 6),
        ]
        for a, b1, c in lines:
            if self.board[a] == self.board[b1] == self.board[c] != " ":
                return True
        return False

    def is_draw(self):
        return all(cell != " " for cell in self.board) and not self.winner

    def get_available_moves(self):
        return [i for i, cell in enumerate(self.board) if cell == " "]

    def play(self):
        print("Welcome to Tic-Tac-Toe!")
        self.print_board()
        while not self.winner and not self.is_draw():
            if self.current_player == "X":
                # Human player
                try:
                    move = int(input("Enter your move (1-9): ")) - 1
                except ValueError:
                    print("Please enter a number between 1 and 9.")
                    continue
                if move < 0 or move > 8:
                    print("Invalid move. Choose a number between 1 and 9.")
                    continue
                if not self.make_move(move):
                    print("Cell already taken. Try again.")
                    continue
            else:
                # Simple AI: random move
                move = random.choice(self.get_available_moves())
                print(f"Computer chooses position {move + 1}")
                self.make_move(move)
            self.print_board()

        if self.winner:
            print(f"Player {self.winner} wins!")
        else:
            print("It's a draw!")

if __name__ == "__main__":
    game = TicTacToe()
    game.play()
