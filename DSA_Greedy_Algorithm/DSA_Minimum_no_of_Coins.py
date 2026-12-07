'''Minimum Coins'''

'''Given an integer n representing a target value and an infinite supply of coins of denominations 1, 2, 5, and 10,
find the minimum number of coins required to make the value n.'''


# Examples:

# Input: n = 39
# Output: 6

# Explanation:
# 39 can be formed using 3 coins of 10 rupees, 1 coin of 5 rupees and 2 coins of 2 rupees;
# so minimum coins required are 6.


# Input: n = 121
# Output: 13

# Explanation:
# 121 can be formed using 12 coins of 10 rupees and 1 coin of 1 rupees.


from typing import List


class Coins:
    
    coins = [1, 2, 5, 10]
    
    def min_coins(self, n: int):
        
        result: List[int] = []
        
        for i in range(len(self.coins)-1, -1, -1):
            
            while (n >= self.coins[i]):
                
                n -= self.coins[i]
                
                result.append(self.coins[i])
                
        return result



# MAIN/DRIVER CODE:

coin_list = Coins()

value = 121

req_coins = coin_list.min_coins(value)

print(f"\nCoins required to meet the value: {req_coins}\nTotal no. of coins: {len(req_coins)}\n")

