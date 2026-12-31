class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        max_profit = 0
        buy, sell = 0, 1

        for i in range(sell, len(prices)):
            max_profit = max((- prices[buy] + prices[sell]), max_profit) 

            if prices[buy] > prices[sell]:
                buy += 1
                sell += 1
            else:
                sell += 1
        return max_profit 