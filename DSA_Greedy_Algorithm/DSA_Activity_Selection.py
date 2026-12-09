'''Activity Selection

Given two arrays start[] and finish[], where start[i] and finish[i] represent the start time and finish time of the i-th activity,
find the maximum number of activities that a single person can perform.

A person can perform only one activity at a time, and no two selected activities can overlap.
# If an activity finishes at time x, the next selected activity must start at a time greater than x.'''


# Examples:

# Input: start[] = [1, 3, 0, 5, 8, 5], finish[] = [2, 4, 6, 7, 9, 9]
# Output: 4

# Explanation:
# One possible selection is activities {0, 1, 3, 4} with time intervals (1, 2), (3, 4), (5, 7), and (8, 9).
# Each activity starts after the previous one finishes, so a total of 4 activities can be performed.


# Input: start[] = [10, 12, 20], finish[] = [20, 25, 30]
# Output: 1

# Explanation: Activity 0 finishes at time 20, and activity 2 also starts at time 20.
# Since the next activity must start after the previous one finishes, they cannot both be selected.
# Hence, only one activity can be performed.

from typing import List


class Activity:
    
    def __init__(self, start: List[int], end: List[int]):
        self.start = start
        self.end = end
        

class Solution:
    
    def max_activity(self, start, end):
        
        l = len(end)
        
        act = [Activity(start[i], end[i]) for i in range(l)]
        
        act.sort(key = lambda x: (x.end, x.start))
        
        last_act = act[0].end
        
        count = 1
        
        for i in range(1, l):
            
            if (act[i].start > last_act):
                count += 1
                last_act = act[i].end
        
        return count



# Test Run:

acts = Solution()

start = [1, 3, 0, 5, 8, 5]
finish = [2, 4, 6, 7, 9, 9]

print(acts.max_activity(start, finish))
        