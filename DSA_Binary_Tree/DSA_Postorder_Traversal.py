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



'''POSTORDER TRAVERSAL'''

def postorder(node, res):
    
    if node is None:
        return
    
    postorder(node.left, res)
    
    postorder(node.right, res)
    
    res.append(node.val)



# TEST RUN:

result = []

postorder(root, result)

print("\nPostorder Traversal of Binary Tree:", *result)
    