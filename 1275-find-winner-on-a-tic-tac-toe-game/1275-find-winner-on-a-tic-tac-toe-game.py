
class Solution:
    def tictactoe(self, moves: list[list[int]]) -> str:
        board = [[""] * 3 for _ in range(3)]

        x = []
        o = []

        for i in range(len(moves)):
            if i % 2 == 0:
                x.append(moves[i])
            else:
                o.append(moves[i])

        # Check X moves
        for r, c in x:
            board[r][c] = "A"

            if (
                (board[r][0] != "" and board[r][0] == board[r][1] == board[r][2])
                or
                (board[0][c] != "" and board[0][c] == board[1][c] == board[2][c])
                or
                (board[0][0] != "" and board[0][0] == board[1][1] == board[2][2])
                or
                (board[0][2] != "" and board[0][2] == board[1][1] == board[2][0])
            ):
                return "A"

        # Check O moves
        for r, c in o:
            board[r][c] = "B"

            if (
                (board[r][0] != "" and board[r][0] == board[r][1] == board[r][2])
                or
                (board[0][c] != "" and board[0][c] == board[1][c] == board[2][c])
                or
                (board[0][0] != "" and board[0][0] == board[1][1] == board[2][2])
                or
                (board[0][2] != "" and board[0][2] == board[1][1] == board[2][0])
            ):
                return "B"

        if len(moves) == 9:
            return "Draw"

        return "Pending"
