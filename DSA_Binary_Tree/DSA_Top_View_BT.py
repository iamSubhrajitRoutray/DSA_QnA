'''Top View of Binary Tree
Q)
Given a binary tree, task is to return its top view.
The top view of a binary tree is the set of nodes visible when the tree is viewed from the top.

Return the nodes from the leftmost node to the rightmost node.

If multiple nodes overlap at the same horizontal position,
only the topmost (closest to the root) node is included in the view.'''


# Examples:
    
# Input: root = [1, 2, 3]
# Output: [2, 1, 3]
'''
    1
   / \
  2   3
'''
# Explanation: The Green colored nodes represents the top view in the below Binary tree


# Example 2:

# Input: root = [10, 20, 30, 40, 60, 90, 100]
# Output: [40, 20, 10, 30, 100]
'''
     -10
     /  \
    9    20
        /  \
       15   7
'''
# Explanation: The Green colored nodes represents the top view in the below Binary tree.


from collections import deque
from typing import Optional


class TreeNode:
    
    def __init__(self, data = 0, left = None, right = None):
        self.data = data
        self.left = left
        self.right = right
        
    

class BinaryTree:
    
    def top_view(self, root: Optional[TreeNode]) -> list[int]:
        
        answer = []
        
        result = dict()
        
        queue = deque([])
        
        if root is None:
            return answer
        
        queue.append([root, 0])
        
        while queue:
            
            e, line = queue.popleft()
            
            if line not in result:
                result[line] = e.data
            
            if e.left is not None:
                queue.append([e.left, line - 1])
                
            if e.right is not None:
                queue.append([e.right, line + 1])
                
        for value in sorted(result.items()):
            answer.append(value[1])
        
        return answer
    
    
   
# TEST CASE:

root = TreeNode(-10,
    TreeNode(9),
    TreeNode(20,
        TreeNode(15), TreeNode(7)))

sol = BinaryTree()

view = sol.top_view(root)

print(f"\nVisible nodes from the top view: {view}\n")
                
            