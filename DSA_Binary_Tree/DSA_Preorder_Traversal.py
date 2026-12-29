'''1. Preorder Traversal (Root → Left → Right)

Intuition & “Why” ->

You are a scout: you capture the root first (mark it visited), then explore deeper on the left branch,
then on the right.

Great for copying a tree (clone its structure).'''



class Node:
    
    # def __init__(self, val):
    #     self.val = val
    #     self.left: Node | None = None
    #     self.right: Node | None = None


    def __init__(self, val = 0, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right


    
# Create Binary Tree


#       1
#      /  \
#    2     3
#   / \     \
#  4   5     6


'''CREATING NODES'''

# root = Node(1)
# root.left = Node(2)
# root.right = Node(3)
# root.left.left = Node(4)
# root.left.right = Node(5)
# root.right.right = Node(6)

root = Node(1,
    Node(2,
        Node(4), Node(5)),
    Node(3,
        Node(6)))



'''PRE-ORDER TRAVERSAL'''

def preorder(node, res):
    
    if node is None:
        return
    
    res.append(node.val)
    
    preorder(node.left, res)
    
    preorder(node.right, res)
    

# TEST RUN:

result = []

preorder(root, result)

print("\nPreorder Traversal of Bianry Tree:", *result)

