class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def dfs_search(root, target):
    if root is None:
        return False
    if root.val == target:
        return True
    return dfs_search(root.left, target) or dfs_search(root.right, target)

root = Node(5,
            Node(3, Node(2), Node(4)),
            Node(8, None, Node(7)))

print("Found" if dfs_search(root, 7) else "Not Found")