import unittest
from unittest.mock import patch
from io import StringIO
import os
import importlib.util

# --- Helper: load the game module from file path (filename contains a space) ---
def load_game_module():
    here = os.path.dirname(os.path.abspath(__file__))
    game_path = os.path.join(here, "Connect Four.py")
    spec = importlib.util.spec_from_file_location("connect_four_module", game_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

CF = load_game_module()  # Loaded module alias


class TestConnectFourExtended(unittest.TestCase):

    def setUp(self):
        # Create a small board for deterministic tests
        self.board = CF.Board(rows=6, columns=7)

    # ---------------- Board & Piece basics ----------------
    def test_board_str_has_correct_header_and_dividers(self):
        s = str(self.board)
        # Header has column numbers 1..columns
        self.assertIn("  1   2   3   4   5   6   7", s)
        # Divider pattern appears
        self.assertIn("+---+---+---+---+---+---+---+", s)

    def test_basic_piece_insert_bottom(self):
        p = CF.Piece("X")
        ok = p.insert(self.board, 4)  # column 4 (1-based)
        self.assertTrue(ok)
        # Should land on bottom row, column 3 (0-based)
        self.assertEqual(self.board.grid[self.board.rows - 1][3], "X")

    def test_insert_out_of_bounds_fails(self):
        p = CF.Piece("X")
        self.assertFalse(p.insert(self.board, 0))                         # too small
        self.assertFalse(p.insert(self.board, self.board.columns + 1))    # too large

    # ---------------- Gravity via decorator ----------------
    def test_gravity_applies_after_any_insert(self):
        # Manually create floating pieces (holes below). Then trigger gravity by any insert.
        # Column 1: put pieces at rows 0..2 (top area), leave spaces below.
        for r in range(3):
            self.board.grid[r][0] = "X"
        # Pre-condition sanity
        self.assertEqual(self.board.grid[0][0], "X")
        self.assertEqual(self.board.grid[self.board.rows - 1][0], " ")
        # Trigger gravity by inserting a piece elsewhere
        p = CF.Piece("O")
        p.insert(self.board, 7)  # gravity runs for all columns after insert
        # After gravity, the three X's should be at the bottom of column 1 stacked
        col = [self.board.grid[r][0] for r in range(self.board.rows)]
        self.assertEqual(col[-3:], ["X", "X", "X"])

    # ---------------- BombPiece behaviour ----------------
    def test_bombpiece_clears_neighbors_and_self(self):
        # Prepare some pieces around the landing spot in column 4
        # Put an O at bottom of column 4 so bomb lands at row rows-2
        self.board.grid[self.board.rows - 1][3] = "O"
        b = CF.BombPiece()
        b.insert(self.board, 4)
        # Landing position should be (rows-2, col=3)
        landing_row = self.board.rows - 2
        landing_col = 3
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                r = landing_row + dr
                c = landing_col + dc
                if 0 <= r < self.board.rows and 0 <= c < self.board.columns:
                    self.assertEqual(self.board.grid[r][c], " ", f"Cell {(r,c)} should be cleared")

    # ---------------- TeleportPiece behaviour ----------------
    def test_teleportpiece_swaps_with_mirror(self):
        # Drop T in column 2 → landing at (rows-1, 1)
        # Mirror of (rows-1,1) is (0, columns-2)
        mirror_r = 0
        mirror_c = self.board.columns - 2
        self.board.grid[mirror_r][mirror_c] = "Q"

        t = CF.TeleportPiece()
        ok = t.insert(self.board, 2)
        self.assertTrue(ok)

        target_r = self.board.rows - 1
        target_c = 1
        # Should now contain 'Q' and mirror becomes space
        self.assertEqual(self.board.grid[target_r][target_c], "Q")
        self.assertEqual(self.board.grid[mirror_r][mirror_c], " ")

    # ---------------- Column full behaviour ----------------
    def test_insert_into_full_column_returns_false(self):
        p = CF.Piece("X")
        # Fill column 1
        for _ in range(self.board.rows):
            self.assertTrue(p.insert(self.board, 1))
        # Next insert should fail
        self.assertFalse(p.insert(self.board, 1))

    # ---------------- Player printing and choose_piece parsing ----------------
    def test_player_str_counts_pieces_sorted(self):
        player = CF.Player("Alice", "X")
        player.add_piece("X", 2)
        player.add_piece("B", 1)
        player.add_piece("T", 3)
        s = str(player)
        # Expect sorted symbols B, T, X in output
        self.assertIn("Alice's pieces -> B: 1, T: 3, X: 2", s)

    def test_player_choose_piece_valid_and_invalid(self):
        player = CF.Player("Bob", "O")
        player.add_piece("O", 1)
        player.add_piece("B", 1)

        # Invalid format
        with patch('builtins.input', return_value="oops"):
            self.assertIsNone(player.choose_piece())

        # Non-integer column
        with patch('builtins.input', return_value="O three"):
            self.assertIsNone(player.choose_piece())

        # Valid
        with patch('builtins.input', return_value="B 4"):
            res = player.choose_piece()
        self.assertIsNotNone(res)
        piece, col = res
        self.assertEqual(piece.symbol, "B")
        self.assertEqual(col, 4)

    # ---------------- Integration: simple winning pattern ----------------
    def test_horizontal_four_in_a_row_scenario(self):
        # Simulate dropping four X's in columns 1..4 on the bottom row
        p = CF.Piece("X")
        for c in (1, 2, 3, 4):
            self.assertTrue(p.insert(self.board, c))
        bottom = "".join(self.board.grid[self.board.rows - 1][:4])
        self.assertEqual(bottom, "XXXX")


if __name__ == '__main__':
    unittest.main()
