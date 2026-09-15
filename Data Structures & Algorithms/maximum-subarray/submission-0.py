class Solution:
    def maxSubArray(self, nums):
        dp = [*nums]  # copy of nums, dp[i] = max subarray sum ending exactly at index i

        # for each position, either start fresh here, or extend the previous subarray
        for i in range(1, len(nums)):
            dp[i] = max(nums[i], nums[i] + dp[i - 1])

        return max(dp)  # best subarray could end anywhere, take the max across all