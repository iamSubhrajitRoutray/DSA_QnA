'''Diameter of Binary Tree

Given the root of a binary tree, return the length of the diameter of the tree.

The diameter of a binary tree is the length of the longest path between any two nodes in a tree. This path may or may not pass through the root.

The length of a path between two nodes is represented by the number of edges between them.'''



# Example 1

'''
     1
    / \
   2   3
  / \
 4   5

'''
# Input: root = [1, 2, 3, 4, 5]
# Output: 3

# Explanation: 3 is the length of the path [4, 2, 1, 3] or [5, 2, 1, 3].


# Example 2:

# Input: root = [1, 2]
# Output: 1



from typing import Optional


class TreeNode:
    
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        

class BinaryTree:
    
    diameter = 0
    
    def height(self, root: Optional[TreeNode]) -> int:
        
        if root is None:
            return 0
        
        left_height = self.height(root.left)
        
        right_height = self.height(root.right)
        
        self.diameter = max(self.diameter, (left_height + right_height))
        
        return 1 + max(left_height, right_height)
    

    def lenght(self, root: Optional[TreeNode]) -> int:
        
        self.diameter = 0
        
        self.height(root)
        
        return self.diameter
    


# TEST RUN:

sol = BinaryTree()

root = TreeNode(1,
    TreeNode(2,
        TreeNode(4), TreeNode(5)),
    TreeNode(3))

answer = sol.lenght(root)

print(f"\nDiameter of the Bianry Tree: {answer}\n")

