class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        cols = set()
        pDia = set()
        nDia = set()

        board = [['.'] * n for _ in range(n)]

        def backTrack(r):
            # stopping condition
            if r == n:
                copy = ["".join(row) for row in board]
                res.append(copy)
                return
            
            for c in range(n):
                if c in cols or r + c in pDia or r - c in nDia:
                    continue

                cols.add(c)
                pDia.add(r + c)
                nDia.add(r - c)
                board[r][c] = 'Q'

                backTrack(r + 1)

                cols.remove(c)
                pDia.remove(r + c)
                nDia.remove(r - c)
                board[r][c] = '.'

        backTrack(0)
        return res 