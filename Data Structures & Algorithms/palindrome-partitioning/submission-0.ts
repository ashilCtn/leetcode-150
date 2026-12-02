class Solution {
    /**
     * @param {string} s
     * @return {string[][]}
     */
    partition(s: string): string[][] {
        const res : string[][] = [];
        const cur : string[] = [];

        const backTrack = (start : number) : void => {
            if ( start === s.length) {
                res.push(cur.slice());
                return;
            }

            for(let end = start; end < s.length; end++){
                let subS = s.slice(start, end + 1)
                if (subS === subS.split("").reverse().join("")){
                    cur.push(subS)
                    backTrack(end + 1)
                    cur.pop();
                }
            }
        }
        backTrack(0);
        return res
    }
}
