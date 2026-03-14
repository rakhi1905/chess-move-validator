# Chess Move Validator - Mini Project

class ChessValidator:
    def __init__(self):
        # 8x8 board (we only validate moves, not full gameplay)
        self.board_size = 8

    def is_within_bounds(self, r, c):
        """Check if position is inside the board."""
        return 0 <= r < self.board_size and 0 <= c < self.board_size

    def validate_move(self, piece, start, end):
        """Validate a move for a given piece."""
        sr, sc = start
        er, ec = end

        # Check bounds
        if not (self.is_within_bounds(sr, sc) and self.is_within_bounds(er, ec)):
            return False

        # Piece movement rules
        if piece.lower() == "pawn":
            # Simplified pawn (white pawns moving up the board)
            if sc == ec:  # forward move
                return (er == sr - 1) or (sr == 6 and er == sr - 2)
            elif abs(ec - sc) == 1 and er == sr - 1:  # diagonal capture
                return True
            else:
                return False

        elif piece.lower() == "rook":
            return sr == er or sc == ec

        elif piece.lower() == "knight":
            return (abs(sr - er), abs(sc - ec)) in [(2, 1), (1, 2)]

        elif piece.lower() == "bishop":
            return abs(sr - er) == abs(sc - ec)

        elif piece.lower() == "queen":
            return (sr == er or sc == ec) or (abs(sr - er) == abs(sc - ec))

        elif piece.lower() == "king":
            return max(abs(sr - er), abs(sc - ec)) == 1

        else:
            return False


# ------------------ DEMO ------------------
if __name__ == "__main__":
    validator = ChessValidator()

    print("Chess Move Validator")
    print("Board is 8x8, positions are row,col (0-7)")
    print("Example: Pawn from (6,0) to (4,0)")

    while True:
        piece = input("\nEnter piece (Pawn/Rook/Knight/Bishop/Queen/King or 'exit'): ")
        if piece.lower() == "exit":
            break

        try:
            sr, sc = map(int, input("Enter start position (row,col): ").split(","))
            er, ec = map(int, input("Enter end position (row,col): ").split(","))
        except:
            print("Invalid input format! Use row,col (e.g., 6,0)")
            continue

        valid = validator.validate_move(piece, (sr, sc), (er, ec))
        print("Valid Move ✅" if valid else "Invalid Move ❌")
