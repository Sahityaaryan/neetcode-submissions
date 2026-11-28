

'''


traversing the array. --> and picking that day as your buying and will have to find the minimum in the remaining array to sell it


if not tehm profit be zero

5 minutes --- it took me 

# approach

1. iterate

for i in range(len(n)):





'''





class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        profit = 0
        max_pr = 0

        for i in range(len(prices)-1, -1, -1):
            price = prices[i]
            max_pr = max(price, max_pr)
            profit = max(max_pr-price,profit)



        return profit
        