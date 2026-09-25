class Solution:
    def jump(self, nums: List[int]) -> int:
        res = 0  # count of jumps made
        l = r = 0  # window [l, r] = all positions reachable with current number of jumps

        while r < len(nums) - 1:  # haven't reached last index yet
            farthest = 0
            # check every position in current window, find farthest reachable spot
            for i in range(l, r + 1):
                farthest = max(farthest, i + nums[i])

            l = r + 1        # next window starts right after current window ends
            r = farthest     # next window ends at farthest reachable position
            res += 1         # used one more jump to get here

        return res