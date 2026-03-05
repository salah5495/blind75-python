# =============================================================================
# PROBLEM: Invert Binary Tree
# LeetCode #226 | Difficulty: Easy | Topic: Trees
# (The problem that "Max Howell couldn't solve" — famous interview story!)
# =============================================================================
#
# PROBLEM STATEMENT:
# Given the root of a binary tree, invert the tree (mirror it), and return its root.
#
# Example:
#       4                4
#      / \              / \
#     2   7    →       7   2
#    / \ / \          / \ / \
#   1  3 6  9        9  6 3  1
#
# =============================================================================
# TREE FUNDAMENTALS (from JS perspective):
# In JS: class TreeNode { constructor(val) { this.val=val; this.left=null; this.right=null; }}
# In Python (same structure, different syntax):
#
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left    # left child
#         self.right = right  # right child
#
# Trees are RECURSIVE structures — every subtree is also a valid tree.
# This means recursive solutions are often elegant and natural.
# =============================================================================

from collections import deque

# Tree node definition (used across all tree problems)
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# =============================================================================
# APPROACH 1: RECURSIVE DFS (Depth First Search) ← Most elegant
# Time: O(n) | Space: O(h) where h = height of tree
# For balanced tree: O(log n) space. For skewed tree: O(n)
# =============================================================================
# INTUITION:
# To invert a tree:
#   1. Swap left and right children
#   2. Recursively invert the left subtree
#   3. Recursively invert the right subtree
#
# It's like: "I'll swap my children, then let each child handle their own subtree"

def invert_tree(root):
    # BASE CASE: If node is None, nothing to invert
    # This handles leaves' "null children" and empty tree
    if not root:  # 'not None' is True in Python — like !null in JS
        return None

    # SWAP left and right children
    # Python allows simultaneous assignment (no temp variable needed!)
    root.left, root.right = root.right, root.left
    # In JS: const temp = root.left; root.left = root.right; root.right = temp;
    # Python is beautiful here — one line, no temp!

    # Recursively invert each subtree
    invert_tree(root.left)   # Now root.left is the OLD right subtree
    invert_tree(root.right)  # Now root.right is the OLD left subtree

    return root  # Return the modified root

# =============================================================================
# RECURSIVE TRACE:
#       4
#      / \
#     2   7
#    / \ / \
#   1  3 6  9
#
# invert_tree(4):
#   swap: 4.left=7, 4.right=2
#   invert_tree(7):  [new left child]
#     swap: 7.left=9, 7.right=6
#     invert_tree(9): no children → return 9
#     invert_tree(6): no children → return 6
#     return 7
#   invert_tree(2):  [new right child]
#     swap: 2.left=3, 2.right=1
#     invert_tree(3): no children → return 3
#     invert_tree(1): no children → return 1
#     return 2
#   return 4
#
# Result:
#       4
#      / \
#     7   2
#    / \ / \
#   9  6 3  1  ✓
# =============================================================================

# =============================================================================
# APPROACH 2: ITERATIVE BFS (Breadth First Search)
# Time: O(n) | Space: O(n)
# =============================================================================
# INTUITION:
# Process nodes level by level using a queue.
# At each node, swap its children, then add children to queue for processing.

def invert_tree_bfs(root):
    if not root:
        return None

    queue = deque([root])  # deque is like an array used as a queue
                           # In JS: const queue = [root];

    while queue:           # While there are nodes to process
        node = queue.popleft()  # Remove from front (O(1) with deque!)
                                # In JS: const node = queue.shift();

        # Swap this node's children
        node.left, node.right = node.right, node.left

        # Add children to queue (if they exist)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    return root

# =============================================================================
# APPROACH 3: ITERATIVE DFS (using a stack)
# Time: O(n) | Space: O(n)
# =============================================================================

def invert_tree_dfs_iterative(root):
    if not root:
        return None

    stack = [root]  # Use a list as a stack

    while stack:
        node = stack.pop()  # Remove from top of stack (last element)

        # Swap children
        node.left, node.right = node.right, node.left

        # Push children onto stack
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)

    return root

# =============================================================================
# HELPER FUNCTIONS (for testing)
# =============================================================================

def list_to_tree(values):
    """Convert a list (level-order) to a binary tree. None = missing node."""
    if not values:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    i = 1

    while queue and i < len(values):
        node = queue.popleft()

        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1

        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1

    return root

def tree_to_list(root):
    """Convert a binary tree to level-order list for comparison."""
    if not root:
        return []

    result = []
    queue = deque([root])

    while queue:
        node = queue.popleft()
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)

    # Remove trailing None values
    while result and result[-1] is None:
        result.pop()

    return result

# =============================================================================
# TEST CASES
# =============================================================================
if __name__ == "__main__":
    test_cases = [
        ([4, 2, 7, 1, 3, 6, 9], [4, 7, 2, 9, 6, 3, 1]),
        ([2, 1, 3], [2, 3, 1]),
        ([], []),
    ]

    print("=" * 50)
    print("Invert Binary Tree - Test Results")
    print("=" * 50)

    for input_list, expected in test_cases:
        root = list_to_tree(input_list)
        inverted = invert_tree(root)
        result = tree_to_list(inverted)
        status = "✅ PASS" if result == expected else "❌ FAIL"
        print(f"{status} | input={input_list} | expected={expected} | got={result}")

# =============================================================================
# KEY INSIGHT:
# Tree problems almost always have a beautiful recursive solution.
# The key is identifying:
# 1. BASE CASE: What do we do with None / leaf nodes?
# 2. RECURSIVE CASE: What do we do at each node, and what do we recurse on?
#
# DFS vs BFS for trees:
# - DFS (recursive/stack): Goes deep first. Natural with recursion.
#   Good for: path problems, depth, height, comparing subtrees
# - BFS (queue): Goes wide first. Level by level.
#   Good for: level-order traversal, min depth, connect level nodes
#
# COMPLEXITY SUMMARY:
# All approaches: Time O(n), must visit every node
# Recursive DFS:  Space O(h) where h = tree height
# BFS / Iterative DFS: Space O(n) in worst case (full last level in queue)
# =============================================================================
