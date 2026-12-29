'''Balanced Binary Tree
Q)
You are given the root of a binary tree. Your task is to determine whether the tree is height-balanced.

A binary tree is considered height-balanced if, for every node in the tree:

The height difference between its left and right subtrees is at most 1.
Both left and right subtrees are also height-balanced.'''


# Example 1

# Input: root = [3, 9, 20, null, null, 15, 7]
'''
        3
       / \
      9   20
         /  \
        15   7
'''

# Output: True



# Example 2

# Input: root = [1, 2, 2, 3, 3, null, null, 4, 4]

'''
        1
       / \
      2   2
     / \
    3   3
   / \
  4   4
'''
# Output: False

# Explanation: The left subtree has height 3 more than the right subtree, so it is unbalanced.


from typing import Optional


class TreeNode:
    
    def __init__(self, data=0, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right



class BianryTree:
    
    def balancing(self, root: Optional[TreeNode]) -> int:
        
        if root is None:
            return 0
        
        left_height = self.balancing(root.left)
        
        if left_height == -1:
            return -1
        
        right_height = self.balancing(root.right)
        
        if right_height == -1:
            return -1
        
        if abs(left_height - right_height) > 1:
            return -1
        
        return 1 + max(left_height, right_height)
    
    
    def is_balanced(self, root: Optional[TreeNode]) -> bool:
        
        value = self.balancing(root)
        
        if value == -1:
        
            return False
        
        return True
    
    

# TEST RUN:

root = TreeNode(3,
    TreeNode(9),
    TreeNode(20, TreeNode(15),
    TreeNode(7)))

#         3
#        / \
#       9   20
#          /  \
#         15   7


sol = BianryTree()

ans = sol.is_balanced(root)

print(f"\nIs the tree height-balanced? : {ans}\n")
        