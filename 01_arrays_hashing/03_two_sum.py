# =============================================================================
# PROBLEM 3: Two Sum
# LeetCode #1 | Difficulty: Easy | Topic: Arrays & Hashing
# THE MOST FAMOUS DSA INTERVIEW PROBLEM — know this cold!
# =============================================================================
#
# PROBLEM STATEMENT:
# Given an array of integers nums and an integer target,
# return INDICES of the two numbers that add up to target.
# You may assume exactly one solution exists.
# You may not use the same element twice.
#
# Example 1: nums = [2, 7, 11, 15], target = 9  → [0, 1]  (2 + 7 = 9)
# Example 2: nums = [3, 2, 4],      target = 6  → [1, 2]  (2 + 4 = 6)
# Example 3: nums = [3, 3],         target = 6  → [0, 1]  (3 + 3 = 6)
#
# =============================================================================
# THE CORE TRICK:
# For each number x, we need to find: target - x
# Example: target=9, x=2 → we need 7
#          target=9, x=7 → we need 2  ← already saw it!
#
# This "what's my complement?" pattern appears in MANY problems.
# =============================================================================

# -----------------------------------------------------------------------------
# APPROACH 1: BRUTE FORCE
# Time: O(n²) | Space: O(1)
# -----------------------------------------------------------------------------
# Check every pair of numbers. If they sum to target, return their indices.

def two_sum_brute(nums, target):
    n = len(nums)

    for i in range(n):             # Pick first number
        for j in range(i + 1, n): # Pick second number (always after i)
            if nums[i] + nums[j] == target:
                return [i, j]

    return []  # Problem guarantees a solution, but good practice

# Why O(n²)? For every element, we scan all elements after it → n*(n-1)/2 checks

# -----------------------------------------------------------------------------
# APPROACH 2: HASH MAP (One Pass) ← OPTIMAL
# Time: O(n) | Space: O(n)
# -----------------------------------------------------------------------------
# INTUITION:
# As we walk through the array, for each number we ask:
# "Have I already seen the number that would COMPLETE this pair?"
#
# complement = target - current_number
#
# We store each number's INDEX in a hash map as we go.
# If we find the complement in the map, we're done!
#
# The magic: we find the answer in ONE pass — before we even finish the array.

def two_sum(nums, target):
    # Maps: number → its index
    # Example after processing: {2: 0, 7: 1}
    seen = {}  # like {} or new Map() in JS

    # enumerate gives us both index and value
    # Like: nums.forEach((num, i) => ...) in JS
    for i, num in enumerate(nums):

        complement = target - num  # What number do we NEED?
        # Example: target=9, num=2 → complement=7

        if complement in seen:     # Have we seen the complement before?
            # YES! complement is at index seen[complement]
            # Current number is at index i
            return [seen[complement], i]

        # NO — store current number and its index for future lookups
        seen[num] = i

    return []  # Never reached if problem guarantees a solution

# =============================================================================
# LINE BY LINE TRACE:
# nums = [2, 7, 11, 15], target = 9
#
# seen = {}
#
# i=0, num=2:
#   complement = 9 - 2 = 7
#   7 in {} ? No
#   seen = {2: 0}
#
# i=1, num=7:
#   complement = 9 - 7 = 2
#   2 in {2: 0} ? YES! → return [seen[2], 1] = [0, 1] ✓
#
# nums = [3, 2, 4], target = 6
#
# seen = {}
#
# i=0, num=3:
#   complement = 6 - 3 = 3
#   3 in {} ? No
#   seen = {3: 0}
#
# i=1, num=2:
#   complement = 6 - 2 = 4
#   4 in {3: 0} ? No
#   seen = {3: 0, 2: 1}
#
# i=2, num=4:
#   complement = 6 - 4 = 2
#   2 in {3: 0, 2: 1} ? YES! → return [seen[2], 2] = [1, 2] ✓
#
# TRICKY CASE: nums = [3, 3], target = 6
# i=0, num=3:
#   complement = 3
#   3 in {} ? No
#   seen = {3: 0}
#
# i=1, num=3:
#   complement = 3
#   3 in {3: 0} ? YES! → return [0, 1] ✓
#   (We don't use the same element twice because we check BEFORE adding to seen)
# =============================================================================

# =============================================================================
# WHY THIS WORKS (The Insight):
#
# For pair (a, b) where a + b = target:
#   - When we process b: we check if (target - b) = a is in seen
#   - Since a comes BEFORE b in the array, it's already in seen!
#   - We find b before even completing the array
#
# The ORDER matters:
#   ✅ Check complement FIRST, THEN add current to seen
#   This ensures we don't accidentally use the same element twice
#   (e.g., [3,3] target=6 — we find the answer when processing the 2nd 3)
# =============================================================================

# =============================================================================
# TEST CASES
# =============================================================================
if __name__ == "__main__":
    test_cases = [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),
        ([3, 3], 6, [0, 1]),
        ([1, 5, 3, 7], 8, [1, 3]),    # 5 + 3 = 8? No. 1+7=8 → [0,3]
        ([-1, -2, -3, -4, -5], -8, [2, 4]),  # Negative numbers work too!
    ]

    print("=" * 50)
    print("Two Sum - Test Results")
    print("=" * 50)

    for nums, target, expected in test_cases:
        result = two_sum(nums, target)
        status = "✅ PASS" if result == expected else "❌ FAIL"
        print(f"{status} | nums={nums}, target={target} | expected={expected} | got={result}")

# =============================================================================
# KEY INSIGHT:
# The complement pattern: "I need X, did I see X yet?"
# This transforms O(n²) search (find matching pair) into O(n) with a hash map.
#
# This pattern generalizes to:
# - Three Sum (use two sum as inner loop)
# - Four Sum
# - Any "find elements that satisfy a condition" problem
#
# COMPLEXITY SUMMARY:
# Brute Force: Time O(n²), Space O(1)
# Hash Map:    Time O(n),  Space O(n)  ← Always use this!
# =============================================================================
