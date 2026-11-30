class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        def backTracking(i, cur):
            if i == len(nums):
                res.append(cur.copy())
                return 
            
            cur.append(nums[i])
            backTracking(i + 1, cur)

            cur.pop()
            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1
            backTracking(i + 1, cur)

        backTracking(0, [])
        return res