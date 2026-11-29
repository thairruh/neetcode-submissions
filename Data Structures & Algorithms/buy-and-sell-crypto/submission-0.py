class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        # optimized

        max_prof = 0

        buy, sell = 0, 1

        while sell < len(prices):
            
            if prices[sell] < prices[buy]:
                buy = sell
                sell += 1
                continue

            profit = prices[sell] - prices[buy]
            
            if profit > max_prof:
                max_prof = profit

            sell += 1

        return max_prof
            



            