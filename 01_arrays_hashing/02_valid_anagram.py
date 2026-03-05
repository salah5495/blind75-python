# =============================================================================
# PROBLEM 2: Valid Anagram
# LeetCode #242 | Difficulty: Easy | Topic: Arrays & Hashing
# =============================================================================
#
# PROBLEM STATEMENT:
# Given two strings s and t, return True if t is an anagram of s, False otherwise.
# An anagram is a word formed by rearranging the letters of another word.
#
# Example 1: s = "anagram", t = "nagaram"  → True
# Example 2: s = "rat",     t = "car"      → False
#
# CONSTRAINTS:
# - s and t consist of lowercase English letters only
# - 1 <= len(s), len(t) <= 5 * 10^4
#
# =============================================================================
# JS vs PYTHON NOTE:
# In JS, counting chars might look like:
#   const count = {};
#   for (const c of s) count[c] = (count[c] || 0) + 1;
#
# In Python, we use dict.get(key, default):
#   count[c] = count.get(c, 0) + 1
# OR we use the Counter class which does it automatically!
# =============================================================================

# -----------------------------------------------------------------------------
# APPROACH 1: SORTING
# Time: O(n log n) | Space: O(n)
# -----------------------------------------------------------------------------
# INTUITION: Two strings are anagrams if they have the SAME characters.
# If we sort both strings, anagrams will become IDENTICAL.
# "anagram" sorted → "aaagmnr"
# "nagaram" sorted → "aaagmnr"
# They match → anagrams!

def is_anagram_sort(s, t):
    # If lengths differ, can't be an anagram (quick early exit)
    if len(s) != len(t):
        return False

    # sorted() on a string returns a list of sorted characters
    # "".join() converts it back to a string for comparison
    return sorted(s) == sorted(t)
    # sorted("cat") → ['a', 'c', 't']
    # sorted("act") → ['a', 'c', 't']
    # They're equal → True!

# -----------------------------------------------------------------------------
# APPROACH 2: HASH MAP (CHARACTER COUNT)  ← OPTIMAL
# Time: O(n) | Space: O(1) — at most 26 letters, so space is constant
# -----------------------------------------------------------------------------
# INTUITION:
# Two strings are anagrams if they have EXACTLY THE SAME character frequencies.
# "anagram" → {a:3, n:1, g:1, r:1, m:1}
# "nagaram" → {n:1, a:3, g:1, r:1, m:1}
# Same counts → anagram!
#
# STRATEGY: Count chars in s, then "subtract" chars in t.
# If all counts reach zero → perfect anagram!

def is_anagram(s, t):
    # Quick length check — if different lengths, impossible to be anagram
    if len(s) != len(t):
        return False

    # Create a count dictionary for all 26 letters
    # We'll increment for chars in s, decrement for chars in t
    count = {}  # like {} in JS

    # Count characters in s (increment)
    for char in s:
        # dict.get(key, default) → returns default if key doesn't exist
        # This is like: count[char] = (count[char] || 0) + 1 in JS
        count[char] = count.get(char, 0) + 1

    # "Subtract" characters in t (decrement)
    for char in t:
        count[char] = count.get(char, 0) - 1

    # If s and t are anagrams, every count should be exactly 0
    for val in count.values():  # .values() like Object.values() in JS
        if val != 0:
            return False

    return True

# -----------------------------------------------------------------------------
# APPROACH 3: USING Counter (Pythonic one-liner)
# Time: O(n) | Space: O(1)
# -----------------------------------------------------------------------------
# Counter automatically counts occurrences — like a frequency map factory

from collections import Counter

def is_anagram_counter(s, t):
    # Counter("anagram") → Counter({'a': 3, 'n': 1, 'g': 1, 'r': 1, 'm': 1})
    # Counter objects can be compared directly with ==
    return Counter(s) == Counter(t)

# -----------------------------------------------------------------------------
# APPROACH 4: Array-based counting (fastest for lowercase letters only)
# Time: O(n) | Space: O(1)
# -----------------------------------------------------------------------------
# Since we know only lowercase letters (a-z = 26 chars), use an array of size 26
# Index 0 = 'a', Index 1 = 'b', ..., Index 25 = 'z'

def is_anagram_array(s, t):
    if len(s) != len(t):
        return False

    # Create array of 26 zeros (one slot per letter)
    count = [0] * 26
    # [0] * 26 = [0, 0, 0, ..., 0]  (26 zeros)
    # In JS: new Array(26).fill(0)

    for i in range(len(s)):
        # ord('a') = 97, ord('b') = 98, etc.
        # ord(char) - ord('a') gives us 0-25 index
        # Like: char.charCodeAt(0) - 'a'.charCodeAt(0) in JS
        count[ord(s[i]) - ord('a')] += 1  # increment for s
        count[ord(t[i]) - ord('a')] -= 1  # decrement for t

    # All zeros means perfect anagram
    return all(c == 0 for c in count)
    # all() returns True if ALL elements satisfy condition
    # Like: count.every(c => c === 0) in JS

# =============================================================================
# LINE BY LINE TRACE:
# s = "rat", t = "car"
#
# len("rat") == len("car") → 3 == 3 → continue
#
# Counting s = "rat":
# char='r': count = {'r': 1}
# char='a': count = {'r': 1, 'a': 1}
# char='t': count = {'r': 1, 'a': 1, 't': 1}
#
# Subtracting t = "car":
# char='c': count = {'r': 1, 'a': 1, 't': 1, 'c': -1}
# char='a': count = {'r': 1, 'a': 0, 't': 1, 'c': -1}
# char='r': count = {'r': 0, 'a': 0, 't': 1, 'c': -1}
#
# Check values: 0, 0, 1, -1 → not all zero → return False ✓
# =============================================================================

# =============================================================================
# TEST CASES
# =============================================================================
if __name__ == "__main__":
    test_cases = [
        ("anagram", "nagaram", True),
        ("rat", "car", False),
        ("listen", "silent", True),
        ("hello", "world", False),
        ("a", "a", True),
        ("ab", "ba", True),
        ("ab", "abc", False),  # Different lengths
    ]

    print("=" * 50)
    print("Valid Anagram - Test Results")
    print("=" * 50)

    for s, t, expected in test_cases:
        result = is_anagram(s, t)
        status = "✅ PASS" if result == expected else "❌ FAIL"
        print(f"{status} | s='{s}', t='{t}' | expected={expected} | got={result}")

# =============================================================================
# KEY INSIGHT:
# Character frequency counting is a fundamental pattern.
# When you see "same characters in different order" → think hash map / Counter.
#
# COMPLEXITY SUMMARY:
# Sorting:   Time O(n log n), Space O(n)
# Hash Map:  Time O(n),       Space O(1) — only 26 possible keys
# Counter:   Time O(n),       Space O(1)
# Array:     Time O(n),       Space O(1) — fastest in practice
# =============================================================================
