# =============================================================================
# PROBLEM: Binary Search
# LeetCode #704 | Difficulty: Easy | Topic: Binary Search
# =============================================================================
#
# PROBLEM STATEMENT:
# Given a sorted array of integers nums and an integer target,
# return the INDEX of target. If not found, return -1.
# You must write an algorithm with O(log n) runtime complexity.
#
# Example 1: nums = [-1, 0, 3, 5, 9, 12], target = 9  → 4
# Example 2: nums = [-1, 0, 3, 5, 9, 12], target = 2  → -1
#
# =============================================================================
# WHY O(log n)?
# Each iteration, we ELIMINATE HALF the remaining search space.
# n=1,000,000 → only ~20 iterations! (2^20 = 1,048,576)
# This is the power of binary search on sorted data.
#
# SORTED ARRAY + SEARCH = THINK BINARY SEARCH!
# =============================================================================

# -----------------------------------------------------------------------------
# APPROACH 1: ITERATIVE (preferred in interviews)
# Time: O(log n) | Space: O(1)
# -----------------------------------------------------------------------------
# INTUITION:
# 1. Start with the entire array as your search space
# 2. Check the MIDDLE element
# 3. If middle == target → found it!
# 4. If target < middle → target must be in LEFT half
# 5. If target > middle → target must be in RIGHT half
# 6. Repeat with the narrowed half

def binary_search(nums, target):
    left = 0               # Left boundary of search space
    right = len(nums) - 1  # Right boundary of search space

    while left <= right:   # As long as there's still a valid search space
                           # (left > right means we've exhausted all options)

        # Calculate middle index
        # mid = (left + right) // 2  ← This works but can overflow in some languages
        # Python handles big integers natively so both work, but this is the safe habit:
        mid = left + (right - left) // 2
        # This is like: Math.floor(left + (right - left) / 2) in JS
        # In JS: const mid = Math.floor((left + right) / 2);

        if nums[mid] == target:
            return mid          # Found it! Return the index

        elif nums[mid] < target:
            left = mid + 1      # Target is in the RIGHT half
                                # The mid element is too small, so exclude it

        else:  # nums[mid] > target
            right = mid - 1    # Target is in the LEFT half
                                # The mid element is too big, so exclude it

    return -1  # Target not found (left > right, search space empty)

# -----------------------------------------------------------------------------
# APPROACH 2: RECURSIVE
# Time: O(log n) | Space: O(log n) due to call stack
# -----------------------------------------------------------------------------
def binary_search_recursive(nums, target, left=None, right=None):
    if left is None:
        left = 0
    if right is None:
        right = len(nums) - 1

    # Base case: search space is empty
    if left > right:
        return -1

    mid = left + (right - left) // 2

    if nums[mid] == target:
        return mid
    elif nums[mid] < target:
        return binary_search_recursive(nums, target, mid + 1, right)  # right half
    else:
        return binary_search_recursive(nums, target, left, mid - 1)   # left half

# =============================================================================
# LINE BY LINE TRACE:
# nums = [-1, 0, 3, 5, 9, 12], target = 9
# Indices:  0  1  2  3  4   5
#
# Iteration 1:
#   left=0, right=5
#   mid = 0 + (5-0)//2 = 2
#   nums[2] = 3 < 9 → target in right half
#   left = 3
#
# Iteration 2:
#   left=3, right=5
#   mid = 3 + (5-3)//2 = 4
#   nums[4] = 9 == 9 → FOUND! return 4 ✓
#
# nums = [-1, 0, 3, 5, 9, 12], target = 2
#
# Iteration 1:
#   left=0, right=5, mid=2, nums[2]=3 > 2 → right=1
#
# Iteration 2:
#   left=0, right=1, mid=0, nums[0]=-1 < 2 → left=1
#
# Iteration 3:
#   left=1, right=1, mid=1, nums[1]=0 < 2 → left=2
#
# Iteration 4:
#   left=2 > right=1 → exit while loop → return -1 ✓
# =============================================================================

# =============================================================================
# COMMON BINARY SEARCH BUGS TO AVOID:
#
# 1. Infinite loop when: left = mid (instead of mid + 1)
#    Always do: left = mid + 1  or  right = mid - 1
#    Never: left = mid  (can cause infinite loop when left == right)
#
# 2. Off-by-one: Use  left <= right  (not  left < right)
#    left < right would miss the case where target is at the only remaining element
#
# 3. Wrong mid calculation:
#    ✅ mid = left + (right - left) // 2
#    ⚠️  mid = (left + right) // 2  (works in Python, can overflow in other languages)
# =============================================================================

# =============================================================================
# BINARY SEARCH TEMPLATE (memorize this!):
#
# left, right = 0, len(nums) - 1
# while left <= right:
#     mid = left + (right - left) // 2
#     if nums[mid] == target:
#         return mid           # or do something
#     elif nums[mid] < target:
#         left = mid + 1       # eliminate left half
#     else:
#         right = mid - 1      # eliminate right half
# return -1  # not found
# =============================================================================

# =============================================================================
# TEST CASES
# =============================================================================
if __name__ == "__main__":
    test_cases = [
        ([-1, 0, 3, 5, 9, 12], 9, 4),
        ([-1, 0, 3, 5, 9, 12], 2, -1),
        ([5], 5, 0),            # Single element, found
        ([5], 3, -1),           # Single element, not found
        ([1, 2, 3, 4, 5], 1, 0),  # Target at start
        ([1, 2, 3, 4, 5], 5, 4),  # Target at end
        ([1, 3, 5, 7, 9], 7, 3),
    ]

    print("=" * 50)
    print("Binary Search - Test Results")
    print("=" * 50)

    for nums, target, expected in test_cases:
        result = binary_search(nums, target)
        status = "✅ PASS" if result == expected else "❌ FAIL"
        print(f"{status} | nums={nums}, target={target} | expected={expected} | got={result}")

# =============================================================================
# KEY INSIGHT:
# Binary search is not just for searching arrays!
# Any time you can HALVE your search space based on a condition, use it.
#
# Advanced applications:
# - Search in rotated sorted array
# - Find minimum in rotated sorted array
# - Search a 2D matrix
# - Find median of two sorted arrays
# - "Binary search on the answer" — search over the RESULT SPACE instead of array
#
# COMPLEXITY SUMMARY:
# Time: O(log n) | Space: O(1) iterative, O(log n) recursive
# =============================================================================
