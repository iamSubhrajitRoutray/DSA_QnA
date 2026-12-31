'''Binary Tree Maximum Path Sum
Q)
A path in a binary tree is a sequence of nodes where each pair of adjacent nodes in the sequence has an edge connecting them.
A node can only appear in the sequence at most once. Note that the path does not need to pass through the root.

The path sum of a path is the sum of the node's values in the path.

Given the root of a binary tree, return the maximum path sum of any non-empty path.'''



# Example 1:
'''
    1
   / \
  2   3
'''
# Input: root = [1, 2, 3]
# Output: 6

# Explanation: The optimal path is 2 -> 1 -> 3 with a path sum of 2 + 1 + 3 = 6.



# Example 2:

'''
     -10
     /  \
    9    20
        /  \
       15   7
'''

# Input: root = [-10, 9, 20, null, null, 15, 7]
# Output: 42
# Explanation: The optimal path is 15 -> 20 -> 7 with a path sum of 15 + 20 + 7 = 42.
 

from math import inf
from typing import Optional


class TreeNode:
    
    def __init__(self, val=0, left=None, right=None):
        self.val=val
        self.left=left
        self.right=right
        
        
class BinaryTree:
    
    max_sum = -inf
    
    def fina_path(self, root: Optional[TreeNode]) -> int:
        
        if root is None:
            return 0
        
        left_sum = self.fina_path(root.left)
        
        if left_sum < 0:
            left_sum = 0
        
        right_sum = self.fina_path(root.right)
        
        if right_sum < 0:
            right_sum = 0
        
        self.max_sum = max(self.max_sum, (left_sum + root.val + right_sum))
        
        return root.val + max(left_sum, right_sum)
    
    
    def max_path(self, root: Optional[TreeNode]) -> int:
        
        self.max_sum = 0
        self.fina_path(root)
        return self.max_sum
    
    
   

# TEST RUN:

root = TreeNode(-10,
    TreeNode(9),
    TreeNode(20, TreeNode(15),
    TreeNode(7)))


sol = BinaryTree()

ans = sol.max_path(root)

print(f"\nMaximum Path Sum : {ans}\n")

        