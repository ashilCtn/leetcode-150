class Solution {
    /**
     * @param {string} digits
     * @return {string[]}
     */
    letterCombinations(digits: string): string[] {
        const res : string[] = [];
        const digitToLetter : Record<string, string>= {
            '2': "abc",
            '3': "def",
            '4': "ghi",
            '5': "jkl",
            '6': "mno",
            '7': "pqrs",
            '8': "tuv",
            '9': "wxyz",
        }
        const backTrack = (idx: number, cur : string) : void => {
            // stoping condition
            if ( cur.length === digits.length ) {
                res.push(cur);
                return
            }

            // recursive part 
            for (const c of digitToLetter[digits[idx]]){
                backTrack(idx + 1, cur + c)
            }
        }

        if(digits){
            backTrack(0, "");
        }
        return res
    }
}
