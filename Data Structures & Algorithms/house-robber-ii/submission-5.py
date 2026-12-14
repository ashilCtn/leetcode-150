class Solution:
    def rob(self, nums: List[int]) -> int:
        def helper(nums):
            if not nums: return 0
            if len(nums) == 1: return nums[0]
            prev_1 = max(nums[0], nums[1])
            prev_2 = nums[0]

            for i in range(2, len(nums)):
                cur = max(prev_2 + nums[i], prev_1)
                prev_2 = prev_1
                prev_1 = cur 

            return prev_1
        if not nums: return 0
        if len(nums) == 1: return nums[0]
        return max(helper(nums[: len(nums) - 1]), helper(nums[len(nums) - 1: 0: -1]))