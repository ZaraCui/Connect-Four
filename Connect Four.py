"""
This task will increase the complexity of the game! Instead of boring old Connect Four, we're including some awesome effects to certain pieces. 

This means changing not only the code of those pieces, but also including some additional edge cases around board structure and winning.

BombPiece
The BombPiece will inherit from the regular Piece class and use the symbol "B".

The insert method will follow standard insert rules — find the first available space in the given column — and place the "B" symbol there.

After placing the symbol, it should then:

Remove all pieces in the 8 surrounding tiles (above, below, left, right, and diagonals) and the "B".

Be careful to stay inside the bounds of the board when doing this.

Gravity should then apply to the board automatically via the existing gravity_decorator. (see below)

For example:

If the board looks like this:

  1   2   3   4   5   6   7
+---+---+---+---+---+---+---+
|   |   |   |   |   |   |   |
+---+---+---+---+---+---+---+
|   |   |   |   |   |   |   |
+---+---+---+---+---+---+---+
|   |   |   |   |   |   |   |
+---+---+---+---+---+---+---+
|   |   |   |   |   |   |   |
+---+---+---+---+---+---+---+
|   | X |   |   |   |   |   |
+---+---+---+---+---+---+---+
|   | X | O |   |   |   |   |
+---+---+---+---+---+---+---+
| X | X | X |   | O |   |   |
+---+---+---+---+---+---+---+

And you insert a BombPiece into column 4, the board becomes:

  1   2   3   4   5   6   7
+---+---+---+---+---+---+---+
|   |   |   |   |   |   |   |
+---+---+---+---+---+---+---+
|   |   |   |   |   |   |   |
+---+---+---+---+---+---+---+
|   |   |   |   |   |   |   |
+---+---+---+---+---+---+---+
|   |   |   |   |   |   |   |
+---+---+---+---+---+---+---+
|   | X |   |   |   |   |   |
+---+---+---+---+---+---+---+
|   | X |   |   |   |   |   |
+---+---+---+---+---+---+---+
| X | X |   |   |   |   |   |
+---+---+---+---+---+---+---+

The "O" and "X" pieces around it were destroyed.

TeleportPiece
The TeleportPiece will also inherit from Piece and use the symbol "T".

The insert method should:

Drop to the lowest available space in the selected column.

Then find the mirror location on the board (reflected across both vertical and horizontal centre).
 
If the mirror square contains a symbol (not whitespace), then:

Copy that symbol into the current location.

Place the " " symbol at the mirror location.

If the mirror square is empty, act like a regular insert with " ". i.e. nothing

For example:

If the board looks like this:

  1   2   3   4   5   6   7
+---+---+---+---+---+---+---+
|   |   |   |   |   |   |   |
+---+---+---+---+---+---+---+
|   |   |   |   |   |   |   |
+---+---+---+---+---+---+---+
|   | O |   |   |   |   |   |
+---+---+---+---+---+---+---+
|   | O |   |   |   |   |   |
+---+---+---+---+---+---+---+
|   | X |   |   |   |   |   |
+---+---+---+---+---+---+---+
|   | X | O |   |   | O |   |
+---+---+---+---+---+---+---+
| X | X | X |   | O | X |   |
+---+---+---+---+---+---+---+

And you insert a TeleportPiece into column 6, the board becomes:

  1   2   3   4   5   6   7
+---+---+---+---+---+---+---+
|   |   |   |   |   |   |   |
+---+---+---+---+---+---+---+
|   |   |   |   |   |   |   |
+---+---+---+---+---+---+---+
|   |   |   |   |   |   |   |
+---+---+---+---+---+---+---+
|   | O |   |   |   |   |   |
+---+---+---+---+---+---+---+
|   | X |   |   |   | O |   |
+---+---+---+---+---+---+---+
|   | X | O |   |   | O |   |
+---+---+---+---+---+---+---+
| X | X | X |   | O | X |   |
+---+---+---+---+---+---+---+

Gravity Decorator
Define a function called gravity_decorator. 

The purpose of this decorator is to ensure that your board drops any pieces to their lowest available slot if the ones beneath are deleted or moved (by teleports or bombs). 

It should be applied after the insert functions are run. This function should:

Take one parameter: insert_method (this will be the method being wrapped)

Return a new function (wrapper) that:

Calls the original insert_method

Then applies gravity logic to the board:

Go column by column

For each column, move from the second-last row upward

If any piece is found above an empty space, shift it downward until it settles

Update your logic

Now your game logic will change! You will need to change your game logic in this task to ensure that it can handle the new additions you have made.

When creating players, for every 10 grid squares they should receive 1 teleport piece, and for every 20 grid squares 1 bomb piece.

You will also need to account for the grid changing with empty spaces filling from gravity!

This can also have some flow-on effects. For example, it can cause both players to get 4 in a row on the same turn. 

If this happens it should be counted as a draw. 
"""


#Implement the Gravity Decorator and apply it where applicable
def gravity_decorator(insert_method):
    def wrapper(self, board, column):
        # First, call the original insert() method
        result = insert_method(self, board, column)

        # Apply gravity logic to the board
        for col in range(board.columns):
            # Go from second-last row upward
            for row in range(board.rows - 2, -1, -1):
                if board.grid[row][col] != " ":
                    current_row = row
                    # Drop the piece down until it hits another piece or the bottom
                    while (current_row + 1 < board.rows and board.grid[current_row + 1][col] == " "):
                        board.grid[current_row + 1][col] = board.grid[current_row][col]
                        board.grid[current_row][col] = " "
                        current_row += 1

        return result  # Return the result from the original insert()

    return wrapper

#Copy your previous implementations here to adapt
class Board:
    def __init__(self, rows:int, columns:int):
        self.rows = rows
        self.columns = columns
        # Represent where pieces have been placed with a list of lists
        # Each interior list will represent one row of the board
        # Each index of the row representing the column position
        # Every value in the interior lists should initially be one whitespace character
        self.grid = [[" " for _ in range(columns)] for _ in range(rows)]

    def __str__(self):
        # Build the header line with column numbers
        # Two leading spaces to align with the grid below
        # Then numbers 1..columns separated by three spaces each
        col_numbers = "  " + "   ".join(str(i + 1) for i in range(self.columns)) + "\n"

        # Calculate the divider line for one row
        divider = "+" + "---+" * self.columns + "\n" # End with newline

        # Conduct the full board string
        board_str = col_numbers
        for row in self.grid:
            # Add the horizontal divider above this row
            board_str += divider
            # Build the content line, start with '|'
            # For each cell, add ' {cell} ' and then another '|' to close
            # Finally add a newline
            row_str = "|" + "|".join(f" {cell} " for cell in row) + "|\n"
            board_str += row_str

        # After the last row, add one final divider at the bottom
        board_str += divider

        return board_str


#Define and implement the Piece class
class Piece:
    def __init__(self, symbol:str):
        self.symbol = symbol

    @gravity_decorator
    def insert(self, board, column:int):
        # Convert from 1-based to 0-based index
        column_index = column - 1
        
        # If column index is out of bounds, return False
        if column_index < 0 or column_index >= board.columns:
            return False

        # Scan from bottom row (rows-1) up to row 0
        for row_index in range(board.rows - 1, -1, -1):
            # Find the first empty space 
            if board.grid[row_index][column_index] == " ":
                board.grid[row_index][column_index] = self.symbol
                return True

        # No empty spot found → column is full
        return False

#Define and implement the Player class
class Player:
    def __init__(self, name:str, symbol:str):
        self.name = name
        self.symbol = symbol
        self.hand = [] #  an instance variable to represent the pieces they currently have in their hand

    def add_piece(self, symbol:str, quantity:int):
        for _ in range(quantity):
            if symbol == "B":
                self.hand.append(BombPiece())
            elif symbol == "T":
                self.hand.append(TeleportPiece())
            else:
                self.hand.append(Piece(symbol))

    def __str__(self):
        # Create a dictionary to count how many of each symbol the player has
        counts = {}

        # Loop through each piece in the player's hand
        for piece in self.hand:
            # If the symbol already exists, count + 1; otherwise start at 1
            counts[piece.symbol] = counts.get(piece.symbol, 0) + 1

        # Create a list to store "SYMBOL: count" strings
        parts = []

        # Sort the symbols alphabetically and format their counts
        for symbol in sorted(counts):
            parts.append(f"{symbol}: {counts[symbol]}")

        # Join all parts with comma and space, and add a prefix showing the player's name
        return f"{self.name}'s pieces -> " + ", ".join(parts)


    def choose_piece(self): 
        # Print current hand
        print(self)
        # Prompt the user to choose a piece and column
        user_input = input("Choose a piece to play (symbol and column): ")
        # Split the input into parts by whitespace
        parts = user_input.strip().split()
        
        # Validate basic format: we expect exactly two parts (symbol and column)
        if len(parts) != 2:
            return None

        # Unpack the two parts into variables
        symbol, column_str = parts
        
        # Validate column is an integer
        try:
            column = int(column_str)
        except ValueError:
            return None

        # Find a piece with matching symbol
        for i, piece in enumerate(self.hand):
            if piece.symbol == symbol:
                # Remove it from the hand and return it
                chosen = self.hand.pop(i)
                return [chosen, column]

        # No matching symbol found
        return None

class Game:
    def __init__(self, rows: int, columns: int):
        # Initialize the game with a board of given dimensions
        self.rows = rows
        self.columns = columns
        self.board = Board(rows, columns)  # Create a Board object with specified size
        self.players = []  # This will later hold the two Player objects
        self.current_player = None  # This will track which player's turn it is

    def setup(self):
        # Set up the game by collecting player names and symbols

        # Player 1 setup
        while True:
            # Ask for input: name and symbol separated by space
            player_1 = input("Enter player one's name and symbol: ")
            parts = player_1.strip().split()

            # Expect exactly 2 parts and the symbol must be a single character
            if len(parts) == 2 and len(parts[1]) == 1:
                name1, symbol1 = parts
                player1 = Player(name1, symbol1)  # Create Player object
                break  # Exit loop if valid input received

        # Player 2 setup
        while True:
            player_2 = input("Enter player two's name and symbol: ")
            parts = player_2.strip().split()

            # Check input format
            if len(parts) == 2 and len(parts[1]) == 1:
                name2, symbol2 = parts
                # Ensure player 2 uses a different symbol
                if symbol2 != symbol1:
                    player2 = Player(name2, symbol2)
                    break

        # Store players in the game
        self.players = [player1, player2]

        # Calculate how many pieces each player should get
        total_cells = self.rows * self.columns  # Total cells on the board
        count1 = total_cells // 2 + (total_cells % 2)  # Player 1 gets the extra piece if odd
        count2 = total_cells // 2

        # Give each player the correct number of pieces
        player1.add_piece(symbol1, count1)
        player2.add_piece(symbol2, count2)

        player1.add_piece("B", 2)
        player1.add_piece("T", 4)
        player2.add_piece("B", 2)
        player2.add_piece("T", 4)
    
        """
        total_cells = self.rows * self.columns
        num_teleports = total_cells // 10
        num_bombs = total_cells // 20

        player1.add_piece("T", num_teleports)
        player1.add_piece("B", num_bombs)
        player2.add_piece("T", num_teleports)
        player2.add_piece("B", num_bombs)
        """



        # Set player 1 to start the game
        self.current_player = player1

    def begin(self):
        self.setup()  # Perform game setup before starting main loop

        # Main game loop
        while True:
            print(self.board)  # Display the current state of the board

            # Ask the current player to choose a piece and column
            result = self.current_player.choose_piece()
            if result is None:
                # If the player chooses an invalid piece, then you should continue to make them choose a different piece
                continue

            piece, column = result  # Unpack the chosen piece and column
            success = piece.insert(self.board, column)  # Try to insert piece into the board

            if not success:
                # If column is full, return the piece to the player's hand and retry
                continue

            # Save board and symbol state for checking win condition
            grid = self.board.grid
            symbol = piece.symbol

            # Define helper function to check if current move causes a win
            def check_winner(grid, symbol):
                rows = len(grid)
                cols = len(grid[0])

                # Check 4 connected pieces starting at (r, c) in direction (dr, dc)
                def has_four(r, c, dr, dc):
                    for i in range(4):
                        nr = r + i * dr
                        nc = c + i * dc
                        # If out of bounds or symbol doesn't match, return False
                        if not (0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == symbol):
                            return False
                    return True  # All 4 matched

                # Iterate through every cell to check all possible win directions
                for r in range(rows):
                    for c in range(cols):
                        if grid[r][c] == symbol:
                            if (
                                has_four(r, c, 0, 1) or    # horizontal 
                                has_four(r, c, 1, 0) or    # vertical 
                                has_four(r, c, 1, 1) or    # diagonal 
                                has_four(r, c, 1, -1)      # anti-diagonal 
                            ):
                                return True  # Winning condition met
                return False  # No winner found

            # Check if the current player has won the game
            if check_winner(grid, symbol):
                print(f"{self.current_player.name} wins!") 
                print(self.board)  # Show final board
                return  # End the game

            # Check for draw: if both players have no pieces left
            for player in self.players:
                if len(player.hand) == 0:
                    print(self.board)
                    print("It was a draw!")  # No more moves possible
                    return

            # Switch turns: alternate between player 0 and player 1
            if self.current_player == self.players[0]:
                self.current_player = self.players[1]
            else:
                self.current_player = self.players[0]

#Implement the BombPiece class
class BombPiece(Piece):
    def __init__(self):
        super().__init__("B")

    @gravity_decorator
    def insert(self, board, column:int):
        column_index = column - 1

        if column_index < 0 or column_index >= board.columns:
            return False

        # Find the first empty cell in this column from bottom to top
        row_index = -1
        for r in range(board.rows - 1, -1, -1):
            if board.grid[r][column_index] == " ":
                row_index = r
                break

        # If no empty spot was found, column is full
        if row_index == -1:
            return False

        # Place the BombPiece symbol
        board.grid[row_index][column_index] = self.symbol

        # Clear all 8 surrounding tiles and the bomb itself
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                new_row = row_index + dr
                new_col = column_index + dc

                # Only clear if the cell is within the board
                if 0 <= new_row < board.rows and 0 <= new_col < board.columns:
                    board.grid[new_row][new_col] = " "

        # Re-apply gravity to each column after the explosion
        for col in range(board.columns):
            # Pull down all non-empty pieces in this column
            new_column_cells = []
            for row in range(board.rows - 1, -1, -1):
                if board.grid[row][col] != " ":
                    new_column_cells.append(board.grid[row][col])

            # Refill column from bottom to top
            for row in range(board.rows - 1, -1, -1):
                if new_column_cells:
                    board.grid[row][col] = new_column_cells.pop(0)
                else:
                    board.grid[row][col] = " "

        return True

#Implement the TeleportPiece class
class TeleportPiece(Piece):
    def __init__(self):
        super().__init__("T")

    @gravity_decorator
    def insert(self, board, column: int):
        # Convert 1-based column input to 0-based index
        column_index = column - 1

        # If the column is out of bounds, reject the move
        if column_index < 0 or column_index >= board.columns:
            return False

        # Find the first available space in the column from bottom to top
        row_index = -1
        for r in range(board.rows - 1, -1, -1):
            if board.grid[r][column_index] == " ":
                row_index = r
                break

        if row_index == -1:
            return False  # Column is full

        # Calculate mirror location: reflect across both horizontal & vertical center
        mirror_row = board.rows - 1 - row_index
        mirror_col = board.columns - 1 - column_index

        # If mirror cell is occupied (not whitespace), perform teleportation
        if board.grid[mirror_row][mirror_col] != " ":
            # Mirror has a symbol: copy it, and clear the mirror
            board.grid[row_index][column_index] = board.grid[mirror_row][mirror_col]
            board.grid[mirror_row][mirror_col] = " "
    
        return True




