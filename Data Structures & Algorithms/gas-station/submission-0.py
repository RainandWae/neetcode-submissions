class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        # total gas less than total cost = impossible to finish loop no matter where you start
        if sum(gas) < sum(cost):
            return -1

        # gas left in tank since current start
        total = 0
        # candidate start index
        res = 0

        for i in range(len(gas)):
            # gain gas at station i, spend cost to reach next one
            total += (gas[i] - cost[i])

            # tank went negative, can't reach next station from current start
            # any start between old res and i also fails, so reset and try i + 1
            if total < 0:
                total = 0
                res = i + 1

        # sum(gas) >= sum(cost) guarantees a valid start exists, res is it
        return res