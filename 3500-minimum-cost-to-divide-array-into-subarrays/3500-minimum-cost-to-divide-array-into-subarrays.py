class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        pn = [0] * (n + 1)
        pc = [0] * (n + 1)

        for i in range(n):
            pn[i + 1] = pn[i] + nums[i]
            pc[i + 1] = pc[i] + cost[i]

        dp = [0] + [float("inf")] * n

        for j in range(1, n + 1):
            for i in range(j):
                transition = (
                    dp[i]
                    + pn[j] * (pc[j] - pc[i])
                    + k * (pc[n] - pc[i])
                )
                if transition < dp[j]:
                    dp[j] = transition

        return dp[n]
class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        pn = [0] * (n + 1)
        pc = [0] * (n + 1)

        for i in range(n):
            pn[i + 1] = pn[i] + nums[i]
            pc[i + 1] = pc[i] + cost[i]

        dp = [0] + [float("inf")] * n

        for j in range(1, n + 1):
            for i in range(j):
                transition = (
                    dp[i]
                    + pn[j] * (pc[j] - pc[i])
                    + k * (pc[n] - pc[i])
                )
                if transition < dp[j]:
                    dp[j] = transition

        return dp[n]
