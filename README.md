# Connect Four — Extended Edition 🎮

A Python implementation of the classic **Connect Four** game with exciting new twists:

* **Bomb Pieces** 💣 that explode surrounding tiles.
* **Teleport Pieces** ✨ that swap with mirrored positions.
* **Gravity Decorator** ensures pieces always fall to the lowest available slot.

This project demonstrates **object-oriented programming**, **inheritance**, **decorators**, and **game logic** handling.

---

## Features

### 1. Classic Connect Four

* Two players take turns dropping pieces into a grid.
* First player to connect **four in a row** (horizontal, vertical, or diagonal) wins.
* If the board fills without a winner → it's a draw.

### 2. Special Pieces

* **BombPiece ("B")**

  * Drops like a normal piece.
  * On landing, destroys itself and all **8 surrounding tiles**.
  * Remaining pieces above fall down automatically (gravity).
* **TeleportPiece ("T")**

  * Drops into the chosen column.
  * Swaps with its **mirror position** (across both vertical & horizontal center).
  * If the mirror is empty → it acts like a blank (no symbol placed).

### 3. Gravity Decorator

* Applied to all insert methods.
* After every move:

  * Pieces "fall" downwards to fill empty spaces.
  * Ensures realistic board physics after explosions or teleports.

### 4. Player Inventory

* Players start with a mix of:

  * Normal pieces (`X` or `O`)
  * Bombs (`B`)
  * Teleports (`T`)
* Inventory is displayed each turn, and players select which piece to play.

---

## File Structure

```
.
├── Connect Four.py    # Main game implementation
├── test_connect_four.py
└── README.md          # Project documentation
```

---

## How to Play

1. Clone the repository:

   ```bash
   git clone https://github.com/<your-username>/<your-repo>.git
   cd <your-repo>
   ```

2. Run the game:

   ```bash
   python "Connect Four.py"
   ```

3. Game flow:

   * Enter **player names** and **symbols**.
   * Each turn, a player chooses:

     ```
     SYMBOL COLUMN
     ```

     Example:

     ```
     X 3
     ```

     → places an `X` piece into column 3.

4. The game ends when:

   * A player connects four in a row → **Win!**
   * The board is full with no winner → **Draw!**

---

## Example Gameplay

```
Enter player one's name and symbol: Alice X
Enter player two's name and symbol: Bob O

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
|   |   |   |   |   |   |   |
+---+---+---+---+---+---+---+
|   |   |   |   |   |   |   |
+---+---+---+---+---+---+---+

Alice's pieces -> B: 2, T: 4, X: 21
Choose a piece to play (symbol and column): X 4
```

---

## Concepts Demonstrated

* **Classes & Inheritance** (`Piece`, `BombPiece`, `TeleportPiece`)
* **Decorators** (`gravity_decorator`)
* **Game state management** (`Board`, `Game`, `Player`)
* **User input validation** and error handling
* **Board rendering** with ASCII art

---

## License

This project is for **educational purposes**.
Feel free to extend, modify, or improve the rules! 🚀

