class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total = sum(nums)
        if abs(target) > total or (total + target) % 2:
            return 0

        P = (total + target) // 2
        dp = [0] * (P + 1)
        dp[0] = 1

        for num in nums:
            for a in range(P, num - 1, -1):
                dp[a] += dp[a - num]

        return dp[P]