# Breath First Search
def bfs(root):
    arr = []
    if root:
        print(root.val)
    
    arr.append(root.left)
    arr.append(root.right)
    while len(arr) != 0:
        pick = arr.pop(0)
        if pick:
            print(pick.val)
            arr.append(pick.left)
            arr.append(pick.right)

# Testing BFS Algorithm
# DO NOT CHANGE THIS
#             1
#         /       \
#        2         3
#      /  \      /  \
#     4    5    6    7
#    / \  / \  / \  / \
#   8  9 10 11 12 13 14 15
from tree import TreeNode

def build_tree(depth, start_val=1):
    if depth == 0:
        return None

    root = TreeNode(start_val)
    root.left = build_tree(depth - 1, start_val * 2)
    root.right = build_tree(depth - 1, start_val * 2 + 1)

    return root

root = build_tree(4)

# Run Code Here:
bfs(root)
