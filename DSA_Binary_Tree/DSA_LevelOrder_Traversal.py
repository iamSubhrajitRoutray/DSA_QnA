'''Breadth-First Search in Binary Trees: Level-Order Traversal with Python

Why Level-Order Traversal?

If Depth-First Search (DFS) is like diving deep down one path of a maze,
Breadth-First Search (BFS) is like exploring each floor of a building one level at a time.
In a binary tree, BFS lets us visit all nodes at depth 0 (the root), then depth 1 (its children), then depth 2, and so on.


Level-order traversal (BFS) is the go-to technique for:

Finding the shortest path in unweighted graphs or trees.

Printing a tree level by level (nice for debugging!).

Solving problems like “Zigzag Level Order” or “Average of Levels” on LeetCode.

We will use Python collections.deque as our queue (fast appends/pops) and build a result list of lists, one sublist per level.'''


from collections import deque


class Node:
    
    def __init__(self, val = 0, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right
        

class BFS:
    
    def level_order(self, node) -> list[int]:
        
        res = []
        
        queue = deque([])
        
        queue.append(node)
        
        if node is None:
            return res
        
        while queue:
            
            for _ in range(len(queue)):
                
                e = queue.popleft()
                
                res.append(e.val)
                
                if e.left:
                    queue.append(e.left)
                    
                if e.right:
                    queue.append(e.right)
        
        return res
    




# TEST RUN:

root = Node(1,
    Node(2,
        Node(4), Node(5)),
    Node(3,
        Node(6), Node(7)))


tree = BFS()

result = tree.level_order(root)

print(f"\nLevel Order Traversal: {result}\n")

