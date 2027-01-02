'''Bottom View of Binary Tree
Q)
Given a binary tree, and your task is to return its bottom view.
The bottom view of a binary tree is the set of nodes visible when the tree is viewed from the bottom.

NOTE:-
If there are multiple bottom-most nodes for a horizontal distance from the root,
then the latter one in the level order traversal is considered.'''


# Example 1:-

r'''
        (1)
       /   \
     (2)   (3)
    /   \     \
  (4)   (5)   (6)
'''

# Input : [1, 2, 3, 4, 5, None, 6]

# Output : [4, 2, 5, 3, 6]



# Example 2:-

r'''
            20
          /    \
         8      22
       /   \   /   \
      5     3 4     25
           / \     /
          10  14  28
'''


# Input : [20, 8, 22, 5, 3, 4, 25, None, None, 10, 14, None, None, 28, None]

# Output : [5, 10, 4, 28, 25]


from collections import deque
from typing import Optional

class TreeNode:
    
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        

'''BRUTE FORCE METHOD'''

class BinaryTree:
    
    def bottom_view(self, root: Optional[TreeNode]) -> list[int]:
        
        ans = []
        
        res = {}
        
        queue = deque([])
        
        if root is None:
            return ans
        
        queue.append([root, 0])
        
        while queue:
            
            e, line = queue.popleft()
            
            res[line] = e.val
            
            if e.left:
                queue.append([e.left, line - 1])
            
            if e.right:
                queue.append([e.right, line + 1])
                
        for data in sorted(res.items()):
            ans.append(data[1])
        
        return ans
    


#  TEST RUN:

r'''
        (1)
       /   \
     (2)   (3)
    /   \     \
  (4)   (5)   (6)
'''

root = TreeNode(1,
        TreeNode(2,
            TreeNode(4), TreeNode(5)),
        TreeNode(3,
            None, TreeNode(6)))

sol = BinaryTree()

view = sol.bottom_view(root)

print(f"\nBottom View: {view}\n")