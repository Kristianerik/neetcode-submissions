class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        held = float('-inf')
        sold = 0
        rest = 0

        for p in prices:
            prev_sold = sold
            sold = held + p
            held = max(held, rest - p)
            rest = max(rest, prev_sold)

        return max(sold, rest)