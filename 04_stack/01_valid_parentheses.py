# =============================================================================
# PROBLEM: Valid Parentheses
# LeetCode #20 | Difficulty: Easy | Topic: Stack
# =============================================================================
#
# PROBLEM STATEMENT:
# Given a string s containing just '(', ')', '{', '}', '[' and ']',
# determine if the input string is valid.
#
# A string is valid if:
#   1. Open brackets are closed by the SAME type of bracket
#   2. Open brackets are closed in the CORRECT ORDER
#   3. Every close bracket has a corresponding open bracket
#
# Example 1: s = "()"       → True
# Example 2: s = "()[]{}"   → True
# Example 3: s = "(]"       → False
# Example 4: s = "([)]"     → False
# Example 5: s = "{[]}"     → True
#
# =============================================================================
# WHY STACK?
# Stack = Last In, First Out (LIFO) — like a stack of plates
# The MOST RECENTLY OPENED bracket must be closed FIRST.
# That's exactly what a stack models!
#
# "([{" → the { was opened last, must be closed first → "}])"
#
# In JS: Use an array as a stack with push() and pop()
# In Python: Use a list as a stack with append() and pop()
# =============================================================================

def is_valid(s):
    stack = []  # Acts as our stack — stores unmatched open brackets
                # In JS: const stack = [];

    # Map: closing bracket → its matching opening bracket
    matching = {
        ')': '(',
        ']': '[',
        '}': '{'
    }
    # In JS: const matching = { ')': '(', ']': '[', '}': '{' };

    for char in s:

        if char in matching:
            # char is a CLOSING bracket
            # Check: does it match the most recent OPENING bracket?

            # stack[-1] = top of stack (last appended item)
            # In JS: stack[stack.length - 1]

            if stack and stack[-1] == matching[char]:
                # Top of stack is the matching open bracket → pop it off!
                stack.pop()
            else:
                # Either stack is empty (no open bracket to match)
                # Or top doesn't match this closing bracket
                return False

        else:
            # char is an OPENING bracket → push onto stack
            stack.append(char)

    # If stack is empty → all brackets were matched!
    # If stack has items → some open brackets were never closed
    return len(stack) == 0

# =============================================================================
# LINE BY LINE TRACE:
#
# s = "({[]})"
# stack = []
#
# char='(':  not in matching → push → stack=['(']
# char='{':  not in matching → push → stack=['(', '{']
# char='[':  not in matching → push → stack=['(', '{', '[']
# char=']':  in matching, matching[']']='['
#            stack top = '[' == '[' → match! pop → stack=['(', '{']
# char='}':  in matching, matching['}']='{' 
#            stack top = '{' == '{' → match! pop → stack=['(']
# char=')':  in matching, matching[')']]='('
#            stack top = '(' == '(' → match! pop → stack=[]
#
# stack is empty → return True ✓
#
# s = "([)]"
# stack = []
#
# char='(':  push → stack=['(']
# char='[':  push → stack=['(', '[']
# char=')':  in matching, matching[')']]='('
#            stack top = '[' != '(' → MISMATCH → return False ✓
#
# s = "("
# char='(':  push → stack=['(']
# End of string: stack=['('] not empty → return False ✓
# =============================================================================

# =============================================================================
# TEST CASES
# =============================================================================
if __name__ == "__main__":
    test_cases = [
        ("()", True),
        ("()[]{}", True),
        ("(]", False),
        ("([)]", False),
        ("{[]}", True),
        ("", True),      # Empty string is valid
        ("(", False),    # Unclosed bracket
        (")", False),    # Unmatched closing
        ("((()))", True),
    ]

    print("=" * 50)
    print("Valid Parentheses - Test Results")
    print("=" * 50)

    for s, expected in test_cases:
        result = is_valid(s)
        status = "✅ PASS" if result == expected else "❌ FAIL"
        print(f"{status} | s='{s}' | expected={expected} | got={result}")

# =============================================================================
# KEY INSIGHT:
# Whenever you need to match things in "last opened, first closed" order → STACK.
# 
# Other stack problems you'll see:
# - Min Stack (always know the current minimum)
# - Daily Temperatures (next warmer day)
# - Largest Rectangle in Histogram
# - Evaluate Reverse Polish Notation
#
# THE STACK PATTERN:
# - See an OPENING thing → push it onto the stack
# - See a CLOSING thing → pop from stack and verify it matches
# - After processing → stack should be empty
# =============================================================================
