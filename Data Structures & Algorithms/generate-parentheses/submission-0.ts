class Solution {
    /**
     * @param {number} n
     * @return {string[]}
     */
    
    generateParenthesis(n: number): string[] {
        const res : string[] = []

        const backTrack = (path : string, open: number, close: number) : void => {
            if (open == n && close == n) {
                res.push(path)
                return
            }

            if(open <= n) backTrack(path + '(', open + 1, close)
            if(close < open) backTrack(path + ')', open, close + 1)
            
        }

        backTrack('', 0, 0)

        return res
    }
}
