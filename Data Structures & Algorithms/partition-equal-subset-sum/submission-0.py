class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        # odd total can't be split into 2 equal halves
        if total % 2 != 0:
            return False

        target = total // 2  # need to find a subset that sums to exactly this
        n = len(nums)
        memo = [[-1] * (target + 1) for _ in range(n + 1)]  # memo[i][target] = can we hit target using nums[i:]

        def dfs(i, target):
            # hit target exactly, valid subset found
            if target == 0:
                return True

            # ran out of nums, or overshot target, dead end
            if i >= n or target < 0:
                return False

            # already computed this, reuse cached result
            if memo[i][target] != -1:
                return memo[i][target]

            # try skipping nums[i], or including it, either working is enough
            memo[i][target] = (dfs(i + 1, target) or
                               dfs(i + 1, target - nums[i]))
            return memo[i][target]

        return dfs(0, target)