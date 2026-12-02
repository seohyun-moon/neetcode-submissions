class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        m, M = 0, 0
        diff = 0
        for i in range(1, len(prices)):
            if prices[i] >= prices[M]:
                M = i
            elif prices[i] <= prices[m]:
                m = i
                M = i
            if m < M:
                diff = max(diff, prices[M] - prices[m])
        return diff