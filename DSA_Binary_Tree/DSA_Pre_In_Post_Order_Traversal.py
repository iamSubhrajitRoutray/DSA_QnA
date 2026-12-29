'''1. Preorder Traversal (Root → Left → Right)

Intuition & “Why” ->

You are a scout: you capture the root first (mark it visited), then explore deeper on the left branch,
then on the right.

Great for copying a tree (clone its structure).'''




'''2. Inorder Traversal (Left → Root → Right)

Intuition & “Why”

You are reading a book: you finish the left chapter, then read the root, then tackle the right chapter.
In a binary search tree (BST), inorder traversal gives you sorted order, super useful for checking if a tree is a valid BST.'''



'''3. Postorder Traversal (Left → Right → Root)

Intuition & “Why” ->

You are cleaning the mansion: clean left wing, clean right wing, and finally lock up the main door (root).
Perfect for deleting or freeing nodes: you want to handle children before the parent.'''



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




'''PREORDER TRAVERSAL'''


def preorder(node, preres):
    
    if node is None:
        return
    
    preres.append(node.val)
    
    preorder(node.left, preres)
    
    preorder(node.right, preres)
    
    


'''INORDER TRAVERSAL'''

def inorder(node, inres):

    if node is None:
        return
    
    inorder(node.left, inres)
    
    inres.append(node.val)
    
    inorder(node.right, inres)
    
    

'''POSTORDER TRAVERSAL'''


def postorder(node, postres):
    
    if node is None:
        return
    
    inorder(node.left, postres)
    
    inorder(node.right, postres)
    
    postres.append(node.val)
    
  
    
# TEST RUN:

preres, inres, postres = [], [], []

preorder(root, preres)

inorder(root, inres)

postorder(root, postres)

print(f"\nPreorder traversal: {preres}\n")

print(f"\nInorder traversal: {inres}\n")

print(f"\nPostorder traversal: {postres}\n")