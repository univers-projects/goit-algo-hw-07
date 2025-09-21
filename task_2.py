from typing import Optional

from node import AVLNode


def sum_tree_iterative(root: Optional[AVLNode]) -> int:
    """Returns the sum of all keys in a BST/AVL."""

    if root is None:
        return 0
    total = 0
    stack = [root]
    while stack:
        node = stack.pop()
        total += node.key
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return total


def sum_tree_recursive(node: Optional[AVLNode]) -> int:
    """Returns the sum of all keys in a BST/AVL."""
    if node is None:
        return 0
    return node.key + sum_tree_recursive(node.left) + sum_tree_recursive(node.right)
