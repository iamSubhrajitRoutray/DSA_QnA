'''Fractional Knapsack
Q)
Given two arrays, val[] and wt[] ,
representing the values and weights of items,
and an integer capacity representing the maximum weight a knapsack can hold,
determine the maximum total value that can be achieved by putting items in the knapsack.
You are allowed to break items into fractions if necessary.

Return the maximum value as a double, rounded to 6 decimal places.'''


# Example 1 :

# Input: val[] = [60, 100, 120], wt[] = [10, 20, 30], capacity = 50
# Output: 240.000000

# Explanation:
# By taking items of weight 10 and 20 kg and 2/3 fraction of 30 kg.
# Hence total price will be 60 + 100 + (2/3) * (120) = 240


# Example 2 :

# Input: val[] = [500], wt[] = [30], capacity = 10
# Output: 166.670000

# Explanation:
# Since the item’s weight exceeds capacity, we take a fraction 10/30 of it, yielding value 166.670000.'''

from typing import List


class Solution:
    
    def FractionalKnapsack(self, value: List[int], weight: List[int], capacity: int):
        
        Items = list(zip(value, weight))
        
        Items.sort(key=lambda item: item[0] / item[1], reverse=True)
        
        total = 0
        
        for (val, wt) in (Items):
            
            if (capacity >= wt):
                
                capacity -= wt
                
                total += val
            
            else:
                
                total += ((val / wt) * capacity)
                
        return total
    


# TEST RUN:

sol = Solution()

value = [60, 100, 120]

weight = [10, 20, 30]

capacity = 50

answer = sol.FractionalKnapsack(value, weight, capacity)

print(f"\nMaximum value: {answer}\n")
