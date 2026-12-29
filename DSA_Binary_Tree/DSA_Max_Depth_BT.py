'''Maximum Depth of Binary Tree
Q)
Given the root of a binary tree, return its maximum depth.

A binary tree's maximum depth is the number of nodes along the longest path from the root node down to the farthest leaf node.'''

 

# Example 1:

'''   3
     / \
    9   20
       /  \
      15   7
'''

# Input: root = [3, 9, 20, null, null, 15, 7]
# Output: 3


# Example 2:

# Input: root = [1, null, 2]
# Output: 2



'''RECURSIVE APPROACH'''


class TreeNode:
    
    def __init__(self, val = 0, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right


class Recursion:
    
    def maximum_depth(self, root: TreeNode | None) -> int:
        
        if root is None:
            return 0
        
        left_height = self.maximum_depth(root.left)
        
        right_height = self.maximum_depth(root.right)
        
        return 1 + max(left_height, right_height)
    

# TEST RUN:

root = TreeNode(3,
    TreeNode(9),
    TreeNode(20,
    TreeNode(15), TreeNode(7)))


sol = Recursion()

answer = sol.maximum_depth(root)

print(f"\nMaximum depth of the binary tree: {answer}\n")





'''ITERATION APPROACH'''


from collections import deque
from typing import Optional


class Iteration:
    
    def max_depth(self, node: Optional[TreeNode]) -> int:
        
        queue = deque([])
        
        height = 0
        
        queue.append(node)
        
        while queue:
            
            height += 1
            
            for _ in range(len(queue)):
                
                e = queue.popleft()
                
                if e.left is not None:
                    queue.append(e.left)
                
                if e.right is not None:
                    queue.append(e.right)
        
        return height



# TEST RUN:

root = TreeNode(3,
    TreeNode(9),
    TreeNode(20,
    TreeNode(15), TreeNode(7)))


sol = Iteration()

result = sol.max_depth(root)

print(f"\nMaximum depth: {result}\n")
