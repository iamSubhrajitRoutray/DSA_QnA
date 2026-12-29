'''2. Inorder Traversal (Left → Root → Right)

Intuition & “Why”

You are reading a book: you finish the left chapter, then read the root, then tackle the right chapter.
In a binary search tree (BST), inorder traversal gives you sorted order, super useful for checking if a tree is a valid BST.'''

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


'''INORDER TRAVERSAL'''

def inorder(node, res):
    
    if node is None:
        return
    
    inorder(node.left, res)
    
    res.append(node.val)
    
    inorder(node.right, res)




# TEST RUN:

result = []

inorder(root, result)

print("\nInorder Traversal of the Binary Tree:", *result)

