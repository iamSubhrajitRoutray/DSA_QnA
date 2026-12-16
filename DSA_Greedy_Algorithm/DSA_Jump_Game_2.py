'''Jump Game II
Q)
You are given a 0-indexed array of integers nums of length n. You are initially positioned at index 0.

Each element nums[i] represents the maximum length of a forward jump from index i.
In other words, if you are at index i, you can jump to any index (i + j)where:
0 <= j <= nums[i] and
i + j < n

Return the minimum number of jumps to reach index n - 1.
The test cases are generated such that you can reach index n - 1.'''


# Example 1:

# Input: nums = [2, 3, 1, 1, 4]
# Output: 2

# Explanation:
# The minimum number of jumps to reach the last index is 2. Jump 1 step from index 0 to 1, then 3 steps to the last index.


# Example 2:

# Input: nums = [2, 3, 0, 1, 4]
# Output: 2



'''GREEDY APPROACH'''


class Game:
    
    def jump(self, nums: list[int]) -> int:
        
        n = len(nums)
        
        left, right = 0, 0
        
        jump_count = 0
        
        while (right < n-1):
            
            farthest_jump = 0
            
            for i in range(left, right + 1):
                
                farthest_jump = max(farthest_jump, (i + nums[i]))
                
            left = right + 1
            
            right = farthest_jump
            
            jump_count += 1
        
        return jump_count
  
  

# TEST RUN: 

play = Game()

nums = [2, 3, 0, 1, 4]

answer = play.jump(nums)

print(f"\nMinimum number of jumps to reach the end: {answer}\n")



    
    
''' RECURSIVE APPROACH'''

from typing import List
from math import inf


class JumpGame:
    
    def solution(self, index, jump_count, nums):
        
        if (index >= len(nums) - 1):
            return jump_count
        
        min_jumps = inf
        
        for i in range(1, nums[index] + 1):
            
            min_jumps = min(min_jumps, self.solution(index + i, jump_count + 1, nums))
        
        return min_jumps
    
    
    def jumps(self, nums):
        
        index = 0
        jump_count = 0
        
        self.solution(index, jump_count, nums)
           
  

# TEST RUN: 

play = Game()

nums = [2, 3, 0, 1, 4]

answer = play.jump(nums)

print(f"\nMinimum number of jumps required : {answer}\n")

