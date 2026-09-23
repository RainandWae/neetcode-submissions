class Solution:
    def canJump(self, nums: List[int]) -> bool:
        goal = len(nums) - 1  # position we need to reach, starts as last index

        # go backwards from second-to-last index
        for i in range(len(nums) - 2, -1, -1):
            # if from i we can jump far enough to reach current goal, i becomes new goal
            # (means goal is now reachable from an earlier position too)
            if i + nums[i] >= goal:
                goal = i

        # if goal shrunk all the way to 0, index 0 (start) can reach the end
        return goal == 0