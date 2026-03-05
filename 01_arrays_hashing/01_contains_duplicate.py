# =============================================================================
# PROBLEM 1: Contains Duplicate
# LeetCode #217 | Difficulty: Easy | Topic: Arrays & Hashing
# =============================================================================
#
# PROBLEM STATEMENT:
# Given an integer array nums, return True if any value appears at least twice,
# and return False if every element is distinct.
#
# Example 1: nums = [1, 2, 3, 1]  → True  (1 appears twice)
# Example 2: nums = [1, 2, 3, 4]  → False (all distinct)
# Example 3: nums = [1, 1, 1, 3, 3, 4, 3, 2, 4, 2]  → True
#
# =============================================================================
# JS vs PYTHON NOTE:
# In JS you might do: new Set(nums).size !== nums.length
# In Python:          len(set(nums)) != len(nums)
# Python's set() constructor works the same way as new Set() in JS!
# =============================================================================

# -----------------------------------------------------------------------------
# APPROACH 1: BRUTE FORCE
# Time: O(n²) | Space: O(1)
# -----------------------------------------------------------------------------
# INTUITION: Check every pair of elements. If any two are equal, return True.
# This is the naive approach — don't use in interviews, but understand it first.

def contains_duplicate_brute(nums):
    n = len(nums)

    # Outer loop: pick each element one by one
    for i in range(n):

        # Inner loop: compare it with every element AFTER it
        # We start at i+1 to avoid comparing element with itself
        for j in range(i + 1, n):

            if nums[i] == nums[j]:
                return True  # Found a duplicate!

    return False  # No duplicates found

# Why is this O(n²)?
# For n=5: we do 4+3+2+1 = 10 comparisons ≈ n²/2 → O(n²)

# -----------------------------------------------------------------------------
# APPROACH 2: SORTING
# Time: O(n log n) | Space: O(1) [or O(n) depending on sort implementation]
# -----------------------------------------------------------------------------
# INTUITION: If we sort the array, any duplicates will be ADJACENT.
# Then we just check each element against its neighbor.

def contains_duplicate_sort(nums):
    nums.sort()  # O(n log n) — sorts IN PLACE (modifies original array!)
                 # In JS: nums.sort((a, b) => a - b)

    # After sorting: [1, 1, 2, 3] — duplicates are next to each other
    # Now just check each consecutive pair
    for i in range(len(nums) - 1):  # range(n-1) because we look at i and i+1
        if nums[i] == nums[i + 1]:
            return True

    return False

# -----------------------------------------------------------------------------
# APPROACH 3: HASH SET ← OPTIMAL
# Time: O(n) | Space: O(n)
# -----------------------------------------------------------------------------
# INTUITION: Use a set as a "memory" of what we've seen.
# As we walk through the array, if we see a number we've seen before → duplicate!
#
# Think of it like checking into a hotel:
# - You keep a guest list (the set)
# - Each new guest: "Have you been here before?" → check the list
# - If YES → duplicate found!
# - If NO → add them to the list and continue

def contains_duplicate(nums):
    seen = set()  # Empty set — like new Set() in JS
                  # set() uses {} but we can't write {} for empty set
                  # because {} creates an empty DICT in Python!
                  # Always write set() for empty sets.

    for num in nums:        # Walk through each number
                            # Like: for (const num of nums) in JS

        if num in seen:     # O(1) lookup! Sets use hash tables internally
                            # Like: seen.has(num) in JS
            return True     # We've seen this number before → duplicate!

        seen.add(num)       # Mark this number as seen
                            # Like: seen.add(num) in JS (same syntax!)

    return False            # Walked the whole array, no duplicates

# -----------------------------------------------------------------------------
# APPROACH 4: ONE-LINER (Python style)
# Time: O(n) | Space: O(n)
# -----------------------------------------------------------------------------
# If set has fewer elements than original → some were removed as duplicates

def contains_duplicate_oneliner(nums):
    return len(set(nums)) != len(nums)
    # set(nums) removes all duplicates
    # if lengths differ → there were duplicates

# =============================================================================
# LINE BY LINE TRACE:
# nums = [1, 2, 3, 1]
#
# seen = set()               → {}
# num = 1: 1 in {} ? No     → seen = {1}
# num = 2: 2 in {1} ? No    → seen = {1, 2}
# num = 3: 3 in {1,2} ? No  → seen = {1, 2, 3}
# num = 1: 1 in {1,2,3} ? YES → return True ✓
# =============================================================================

# =============================================================================
# TEST CASES
# =============================================================================
if __name__ == "__main__":
    test_cases = [
        ([1, 2, 3, 1], True),
        ([1, 2, 3, 4], False),
        ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),
        ([1], False),               # Single element — no duplicate possible
        ([], False),                # Empty array — no duplicates
    ]

    print("=" * 50)
    print("Contains Duplicate - Test Results")
    print("=" * 50)

    for nums, expected in test_cases:
        result = contains_duplicate(nums)
        status = "✅ PASS" if result == expected else "❌ FAIL"
        print(f"{status} | nums={nums} | expected={expected} | got={result}")

# =============================================================================
# KEY INSIGHT:
# Whenever you need to track "have I seen this before?", use a SET.
# Sets give O(1) average lookup, insert, and delete.
# This is the #1 most common pattern in Arrays & Hashing problems.
#
# COMPLEXITY SUMMARY:
# Brute Force: Time O(n²),      Space O(1)
# Sorting:     Time O(n log n), Space O(1)
# Hash Set:    Time O(n),       Space O(n)  ← Best time complexity
# =============================================================================
