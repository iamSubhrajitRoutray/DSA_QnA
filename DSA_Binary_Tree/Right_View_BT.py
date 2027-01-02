'''Binary Tree Right Side View
Q)
Given the root of a binary tree, imagine yourself standing on the right side of it,
return the values of the nodes you can see ordered from top to bottom.'''

 

# Example 1:

# Input: root = [1, 2, 3, None, 5, None, 4]

# Output: [1, 3, 4]

# Explanation:

r'''
         1     <--
       /   \
      2     3  <--
       \     \
        5     4  <--
'''


# Example 2:

# Input: root = [1, 2, 3, 4, null, null, null, 5]

# Output: [1, 3, 4, 5]

# Explanation:

r'''

           1     <--
         /   \
        2     3  <--
       /
      4          <--
     /
    5            <--

'''


from collections import deque
from typing import Optional


'''BRUTE FORCE APPROACH'''

class TreeNode:

    def __init__(self, data=0, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right
        

class Solution:
    
    def right_view(self, root:Optional[TreeNode]) -> list[int]:
        
        answer = []
        
        result = dict()
        
        queue = deque()
        
        if root is None:
            return answer

        queue.append([root, 0])
        
        while queue:
            
            e, line = queue.popleft()
            
            result[line] = e.data
            
            if e.left:
                queue.append([e.left, line + 1])
            
            if e.right:
                queue.append([e.right, line + 1])
            
        for value in sorted(result.items()):
            answer.append(value[1])
        
        return answer
    
    
    
# TEST RUN:

sol = Solution()

# root  = TreeNode(1, TreeNode(2, None, TreeNode(5)), TreeNode(3, None, TreeNode(4)))

root  = TreeNode(1,
            TreeNode(2,
                TreeNode(4,
                    TreeNode(5), None),
                None),
            TreeNode(3))

view = sol.right_view(root)

print(f"\nRight View of Binary Tree: {view}\n")
            
        
        

'''OPTIMAL APPROACH'''

# USING REVERSE POST-ORDER (ROOT -> RIGHT -> LEFT)

class BinaryTree:
    
    def viewing(self, root: Optional[TreeNode], level: int, result: list[int]) -> list[int]:
        
        if root is None:
            return result
        
        if len(result) == level:
            result.append(root.data)
        
        if root.right:
            self.viewing(root.right, level+1, result)
            
        if root.left:
            self.viewing(root.left, level+1, result)

        return result
    
    def right_side(self, root: Optional[TreeNode]) -> list[int]:
        
        result = []
        
        level = 0
        
        self.viewing(root, level, result)
        
        return result
    
    
    
# TEST RUN:

sol = BinaryTree()

root  = TreeNode(1, TreeNode(2, None, TreeNode(5)), TreeNode(3, None, TreeNode(4)))

answer = sol.right_side(root)

print(f"\nRight View of Binary Tree: {answer}\n")
            