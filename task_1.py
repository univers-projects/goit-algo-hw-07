from typing import Optional, Any

from node import AVLNode


def min_value_nod_iterative(node: Optional[AVLNode]) -> Optional[Any]:
    """Returns the minimum value in a BST/AVL or None for an empty tree."""

    if node is None:
        return None

    current = node

    while current.left is not None:
        current = current.left
    return current


def min_value_node_recursive(node: Optional[AVLNode]) -> Optional[Any]:
    """Returns the minimum value in a BST/AVL or None for an empty tree."""

    if node is None:
        return None

    if node.left is None:
        return node.key

    return min_value_node_recursive(node.left)
