
class Solution {
    exist(board: string[][], word: string): boolean {
        const ROWS = board.length;
        const COLS = board[0].length;

        const cells = new Set<string>();

        const backTracking = (row: number, col: number, idx: number): boolean => {

            // Stopping conditions
            if (idx === word.length) return true;

            if (
                row < 0 || col < 0 ||
                row >= ROWS || col >= COLS ||
                word[idx] !== board[row][col] ||
                cells.has(`${row},${col}`)
            ) {
                return false;
            }

            // Recursive part
            cells.add(`${row},${col}`);

            const res =
                backTracking(row + 1, col, idx + 1) ||
                backTracking(row - 1, col, idx + 1) ||
                backTracking(row, col + 1, idx + 1) ||
                backTracking(row, col - 1, idx + 1);

            // Backtracking
            cells.delete(`${row},${col}`);

            return res;
        };

        for (let r = 0; r < ROWS; r++) {
            for (let c = 0; c < COLS; c++) {
                if (backTracking(r, c, 0)) return true;
            }
        }

        return false;
    }
}
