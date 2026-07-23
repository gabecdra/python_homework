# Task 6

# TictactoeException class
class TictactoeException(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(message)

# Board class
class Board:
    valid_moves = [
        "upper left", "upper center", "upper right",
        "middle left", "center", "middle right",
        "lower left", "lower center", "lower right"
    ]
    
    def __init__(self):
        self.board_array = [[" " for _ in range(3)] for _ in range(3)]
        self.turn = "X"
        self.last_move = None
    
    def __str__(self):
        lines = []
        lines.append(f" {self.board_array[0][0]} | {self.board_array[0][1]} | {self.board_array[0][2]} \n")
        lines.append("-----------\n")
        lines.append(f" {self.board_array[1][0]} | {self.board_array[1][1]} | {self.board_array[1][2]} \n")
        lines.append("-----------\n")
        lines.append(f" {self.board_array[2][0]} | {self.board_array[2][1]} | {self.board_array[2][2]} \n")
        return "".join(lines)
    
    def move(self, move_string):
        if move_string not in Board.valid_moves:
            raise TictactoeException("That's not a valid move.")
        
        move_index = Board.valid_moves.index(move_string)
        row = move_index // 3
        column = move_index % 3
        
        if self.board_array[row][column] != " ":
            raise TictactoeException("That spot is taken.")
        
        self.board_array[row][column] = self.turn
        self.last_move = (row, column)
        
        # Switch turns
        if self.turn == "X":
            self.turn = "O"
        else:
            self.turn = "X"
    
    def whats_next(self):
        # Check for cat's game (board full)
        cat = True
        for i in range(3):
            for j in range(3):
                if self.board_array[i][j] == " ":
                    cat = False
                    break
            if not cat:
                break
        
        if cat:
            return (True, "Cat's Game.")
        
        # Check for win
        win = False
        
        # Check rows
        for i in range(3):
            if self.board_array[i][0] != " ":
                if self.board_array[i][0] == self.board_array[i][1] and self.board_array[i][1] == self.board_array[i][2]:
                    win = True
                    break
        
        # Check columns
        if not win:
            for i in range(3):
                if self.board_array[0][i] != " ":
                    if self.board_array[0][i] == self.board_array[1][i] and self.board_array[1][i] == self.board_array[2][i]:
                        win = True
                        break
        
        # Check diagonals
        if not win:
            if self.board_array[1][1] != " ":
                if self.board_array[0][0] == self.board_array[1][1] and self.board_array[2][2] == self.board_array[1][1]:
                    win = True
                if self.board_array[0][2] == self.board_array[1][1] and self.board_array[2][0] == self.board_array[1][1]:
                    win = True
        
        if not win:
            if self.turn == "X":
                return (False, "X's turn.")
            else:
                return (False, "O's turn.")
        else:
            # If X just moved and won, X wins
            if self.turn == "O":
                return (True, "X wins!")
            else:
                return (True, "O wins!")

# Main game implementation
if __name__ == "__main__":
    print("=" * 40)
    print("Welcome to Tic-Tac-Toe!")
    print("=" * 40)
    print("\nValid moves:")
    for i, move in enumerate(Board.valid_moves, 1):
        print(f"{i}. {move}")
    print("\n" + "=" * 40)
    
    # Create the board
    board = Board()
    game_over = False
    
    while not game_over:
        print("\n" + str(board))
        
        # Get the current player's turn
        _, turn_message = board.whats_next()
        print(turn_message)
        
        # Get player's move
        move_string = input("Enter your move: ").lower()
        
        try:
            board.move(move_string)
        except TictactoeException as e:
            print(f"Error: {e.message}")
            continue
        
        # Check if the game is over
        game_over, result = board.whats_next()
        
        if game_over:
            print("\n" + str(board))
            print("=" * 40)
            print(f"Game Over! {result}")
            print("=" * 40)