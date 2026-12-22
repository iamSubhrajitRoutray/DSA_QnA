'''Minimum Platforms

Given arrival arr[] and departure dep[] times of trains on the same day,
find the minimum number of platforms needed so that no train waits.
A platform cannot serve two trains at the same time, if a train arrives before another departs, an extra platform is needed.

NOTE:
Time intervals are in the 24-hour format (HHMM) ,
where the first two characters represent hour (between 00 to 23 ) and the last two characters represent minutes (this will be <= 59 and >= 0).

Leading zeros for hours less than 10 are optional (e.g., 0900 is the same as 900).'''


# Examples:

# Input: arr[] = [900, 940, 950, 1100, 1500, 1800], dep[] = [910, 1200, 1120, 1130, 1900, 2000]
# Output: 3

# Explanation:
# There are three trains during the time 9:40 to 12:00. So we need a minimum of 3 platforms.
 
 
# Input: arr[] = [900, 1235, 1100], dep[] = [1000, 1240, 1200]
# Output: 1

# Explanation:
# All train times are mutually exclusive. So we need only one platform.
 

# Input: arr[] = [1000, 935, 1100], dep[] = [1200, 1240, 1130]
# Output: 3

# Explanation:
# All three trains have to be there from 11:00 to 11:30


'''BRUTE FORCE APPROACH'''


class Minimum:
    
    def platforms(self, arr: list[int], dept: list[int]) -> int:
        
        n = len(dept)
        
        ans = 1
        
        for i in range(0, n):
            
            count = 1
            
            for j in range(i+1, n):
                
                if (arr[j] <= dept[i]):
                    count += 1
            
            ans = max(ans, count)
        
        return ans
    
# TEST RUN:

arr = [900, 940, 950, 1100, 1500, 1800]

dept = [910, 1200, 1120, 1130, 1900, 2000]

mp = Minimum()

result = mp.platforms(arr, dept)

print(f"\nMinimum platform needed: {result}\n")



'''OPTIMAL APPRAOCH'''


class Platforms:
    
    def min_platforms(self, arr: list[int], dept: list[int]) -> int:
        
        arr.sort()
        dept.sort()
        
        ans = 1
        count = 1
        
        i = 1
        j = 0
        
        while ((i < len(arr)) and (j < len(dept))):
            
            if (arr[i] <= dept[j]):
                
                count += 1
                i += 1
            
            else:
                
                count -= 1
                j += 1
            
            ans = max(ans, count)
        
        return ans
    

# TEST RUN:

arr = [900, 940, 950, 1100, 1500, 1800]

dept = [910, 1200, 1120, 1130, 1900, 2000]


mp = Platforms()

result = mp.min_platforms(arr, dept)

print(f"\nMinimum platform needed: {result}\n")