# =============================================================================
# PROBLEM: Valid Palindrome
# LeetCode #125 | Difficulty: Easy | Topic: Two Pointers
# =============================================================================
#
# PROBLEM STATEMENT:
# A phrase is a palindrome if, after converting all uppercase letters to lowercase
# and removing all non-alphanumeric characters, it reads the same forward and backward.
#
# Given a string s, return True if it is a palindrome, or False otherwise.
#
# Example 1: "A man, a plan, a canal: Panama" → True
#            Cleaned: "amanaplanacanalpanama" → palindrome!
#
# Example 2: "race a car" → False
#            Cleaned: "raceacar" → not a palindrome
#
# Example 3: " " → True (empty string after cleaning is a palindrome)
#
# =============================================================================
# THE TWO POINTERS PATTERN:
#
# Two pointers is used when you need to compare elements from BOTH ENDS
# or find a pair that satisfies some condition in a sorted array.
#
# Visual:
#   "racecar"
#    ^     ^
#    L     R    ← L and R start at opposite ends
#    → Move toward center, comparing as we go
#
# When to use: 
#   - Palindrome check ✓
#   - Sorted array pair sum
#   - Removing duplicates from sorted array
#   - Merging sorted arrays
# =============================================================================

# -----------------------------------------------------------------------------
# APPROACH 1: CLEAN THEN CHECK
# Time: O(n) | Space: O(n)
# -----------------------------------------------------------------------------
# Step 1: Remove non-alphanumeric chars and lowercase everything
# Step 2: Check if cleaned string == its reverse

def is_palindrome_clean(s):
    # Build cleaned string using list comprehension
    # c.isalnum() → True if c is a letter or digit (a-z, A-Z, 0-9)
    # c.lower() → lowercase version
    cleaned = [c.lower() for c in s if c.isalnum()]
    # "A man, a plan" → ['a', 'm', 'a', 'n', 'a', 'p', 'l', 'a', 'n']

    # Join and check against reversed version
    cleaned_str = "".join(cleaned)
    return cleaned_str == cleaned_str[::-1]
    # [::-1] reverses a string — Python superpower!
    # "hello"[::-1] = "olleh"

# -----------------------------------------------------------------------------
# APPROACH 2: TWO POINTERS (In-place, no extra space) ← OPTIMAL
# Time: O(n) | Space: O(1)
# -----------------------------------------------------------------------------
# INTUITION:
# Place one pointer at the START (left) and one at the END (right).
# Move them toward each other, skipping non-alphanumeric characters.
# At each step, compare the characters they point to.
# If any mismatch → not a palindrome.
# If pointers meet/cross → it's a palindrome!

def is_palindrome(s):
    left = 0           # Start of string
    right = len(s) - 1 # End of string

    while left < right:  # Continue until pointers meet

        # Skip non-alphanumeric characters on the LEFT side
        # (spaces, commas, colons, etc.)
        while left < right and not s[left].isalnum():
            left += 1   # Move left pointer right

        # Skip non-alphanumeric characters on the RIGHT side
        while left < right and not s[right].isalnum():
            right -= 1  # Move right pointer left

        # Now both pointers point to alphanumeric characters
        # Compare them (case-insensitive)
        if s[left].lower() != s[right].lower():
            return False  # Mismatch found → not a palindrome

        # Move both pointers inward
        left += 1
        right -= 1

    return True  # All characters matched!

# =============================================================================
# LINE BY LINE TRACE:
# s = "A man, a plan, a canal: Panama"
#
# left=0, right=29
#
# Iteration 1:
#   left=0: s[0]='A' → isalnum? Yes → don't skip
#   right=29: s[29]='a' → isalnum? Yes → don't skip
#   Compare: 'a'.lower() == 'a'.lower() → 'a' == 'a' → match!
#   left=1, right=28
#
# Iteration 2:
#   left=1: s[1]=' ' → not alnum → left=2
#   left=2: s[2]='m' → alnum → stop skipping
#   right=28: s[28]='m' → alnum → stop skipping
#   Compare: 'm' == 'm' → match!
#   left=3, right=27
#
# ... continues until pointers meet → returns True ✓
#
# s = "race a car"
#
# left=0('r'), right=9('r') → match, left=1, right=8
# left=1('a'), right=8('a') → match, left=2, right=7 (skip space, right=6)
# left=2('c'), right=6('c') → match, left=3, right=5
# left=3('e'), right=5('a') → MISMATCH → return False ✓
# =============================================================================

# =============================================================================
# HELPER: Understanding isalnum()
# =============================================================================
def demo_isalnum():
    chars = ['A', 'z', '0', '9', ' ', ',', ':', '!', '_']
    for c in chars:
        print(f"'{c}'.isalnum() = {c.isalnum()}")
    # 'A' → True, 'z' → True, '0' → True, '9' → True
    # ' ' → False, ',' → False, ':' → False, '!' → False

# =============================================================================
# TEST CASES
# =============================================================================
if __name__ == "__main__":
    test_cases = [
        ("A man, a plan, a canal: Panama", True),
        ("race a car", False),
        (" ", True),                    # Empty after cleaning → palindrome
        ("Was it a car or a cat I saw?", True),
        ("No 'x' in Nixon", True),
        ("hello", False),
    ]

    print("=" * 50)
    print("Valid Palindrome - Test Results")
    print("=" * 50)

    for s, expected in test_cases:
        result = is_palindrome(s)
        status = "✅ PASS" if result == expected else "❌ FAIL"
        print(f"{status} | s='{s[:20]}...' | expected={expected} | got={result}")

# =============================================================================
# KEY INSIGHT:
# Two Pointers shrinks the problem from BOTH ends simultaneously.
# Instead of creating a cleaned copy (O(n) space), we skip invalid chars in-place.
#
# THE TWO POINTER TEMPLATE:
#   left, right = 0, len(arr) - 1
#   while left < right:
#       if condition_met: return result
#       elif should_move_left: left += 1
#       else: right -= 1
#
# COMPLEXITY SUMMARY:
# Clean & Reverse: Time O(n), Space O(n)
# Two Pointers:    Time O(n), Space O(1)  ← Better space!
# =============================================================================
