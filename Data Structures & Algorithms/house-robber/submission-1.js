class Solution {
    /**
     * @param {number[]} nums
     * @return {number}
     */
    rob(nums) {
        if(nums.length === 1) return nums[0]
        if(!nums) return 0 
        let path_1 = nums[0]
        let path_2 = Math.max(nums[0], nums[1])

        for(let i = 2; i < nums.length; i++){
            let cur = Math.max(path_1 + nums[i], path_2)
            path_1 = path_2
            path_2 = cur
        }

        return path_2

    }
}
