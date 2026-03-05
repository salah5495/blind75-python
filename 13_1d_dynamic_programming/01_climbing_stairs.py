# =============================================================================
# PROBLEM: Climbing Stairs
# LeetCode #70 | Difficulty: Easy | Topic: 1D Dynamic Programming
# THE GATEWAY TO DYNAMIC PROGRAMMING — this is where DP clicks!
# =============================================================================
#
# PROBLEM STATEMENT:
# You are climbing a staircase. It takes n steps to reach the top.
# Each time you can climb 1 or 2 steps.
# In how many distinct ways can you climb to the top?
#
# Example 1: n = 2 → 2
#   Way 1: 1 step + 1 step
#   Way 2: 2 steps
#
# Example 2: n = 3 → 3
#   Way 1: 1 + 1 + 1
#   Way 2: 1 + 2
#   Way 3: 2 + 1
#
# =============================================================================
# THE AHA MOMENT — HOW TO THINK ABOUT DP:
#
# At step n, you could have arrived from:
#   - Step n-1 (by taking 1 step) OR
#   - Step n-2 (by taking 2 steps)
#
# So: ways(n) = ways(n-1) + ways(n-2)
#
# This is literally the Fibonacci sequence!
# ways(1) = 1
# ways(2) = 2
# ways(3) = ways(2) + ways(1) = 2 + 1 = 3
# ways(4) = ways(3) + ways(2) = 3 + 2 = 5
# ways(5) = ways(4) + ways(3) = 5 + 3 = 8
#
# When you see: f(n) depends on f(n-1) and f(n-2) → DYNAMIC PROGRAMMING!
# =============================================================================

# -----------------------------------------------------------------------------
# APPROACH 1: NAIVE RECURSION (the "first thought")
# Time: O(2^n) | Space: O(n)
# TOO SLOW — but important to understand why
# -----------------------------------------------------------------------------

def climb_stairs_naive(n):
    # Base cases
    if n <= 1:
        return 1  # 0 or 1 step: only one way

    # Recursive case: from n, we could have come from n-1 or n-2
    return climb_stairs_naive(n - 1) + climb_stairs_naive(n - 2)

# Why is this O(2^n)?
# Each call spawns 2 more calls.
# Tree of calls for n=5:
#                     f(5)
#                 f(4)    f(3)
#             f(3)  f(2)  f(2) f(1)
#           f(2)f(1)...
# Many REPEATED calculations! f(3) is computed twice, f(2) three times, etc.

# -----------------------------------------------------------------------------
# APPROACH 2: MEMOIZATION (Top-Down DP)
# Time: O(n) | Space: O(n)
# -----------------------------------------------------------------------------
# INTUITION: Cache the results so we never compute the same subproblem twice!
# This is called "memoization" — adding memory to recursion.

def climb_stairs_memo(n, memo=None):
    if memo is None:
        memo = {}  # Our cache: {n: result}

    # Check if we already computed this
    if n in memo:
        return memo[n]  # Return cached result instantly!

    # Base cases
    if n <= 1:
        return 1

    # Compute and STORE result before returning
    memo[n] = climb_stairs_memo(n - 1, memo) + climb_stairs_memo(n - 2, memo)
    return memo[n]

# Now each subproblem is solved ONCE → O(n)

# -----------------------------------------------------------------------------
# APPROACH 3: TABULATION (Bottom-Up DP) ← Classic DP
# Time: O(n) | Space: O(n)
# -----------------------------------------------------------------------------
# INTUITION:
# Instead of recursing DOWN from n, BUILD UP from small cases to n.
# Fill a table of answers iteratively.
# This is "bottom-up" DP.

def climb_stairs_tabulation(n):
    if n <= 1:
        return 1

    # dp[i] = number of ways to reach step i
    dp = [0] * (n + 1)  # [0] * (n+1) creates array of n+1 zeros
                         # Like: new Array(n+1).fill(0) in JS

    # Base cases
    dp[0] = 1  # 1 way to be at ground (do nothing)
    dp[1] = 1  # 1 way to reach step 1 (take 1 step)

    # Fill the rest: each step = sum of two previous
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
        # "Ways to reach i" = "come from i-1" + "come from i-2"

    return dp[n]

# Trace for n=5:
# dp = [1, 1, 0, 0, 0, 0]  ← initial
# dp[2] = dp[1] + dp[0] = 1 + 1 = 2
# dp[3] = dp[2] + dp[1] = 2 + 1 = 3
# dp[4] = dp[3] + dp[2] = 3 + 2 = 5
# dp[5] = dp[4] + dp[3] = 5 + 3 = 8
# return dp[5] = 8

# -----------------------------------------------------------------------------
# APPROACH 4: SPACE-OPTIMIZED DP ← OPTIMAL
# Time: O(n) | Space: O(1)
# -----------------------------------------------------------------------------
# INSIGHT: We only ever need the LAST TWO values!
# We don't need the whole array — just two variables rolling forward.

def climb_stairs(n):
    if n <= 1:
        return 1

    prev2 = 1  # dp[0] = 1 (ways to reach step 0)
    prev1 = 1  # dp[1] = 1 (ways to reach step 1)

    for i in range(2, n + 1):
        current = prev1 + prev2  # dp[i] = dp[i-1] + dp[i-2]
        prev2 = prev1            # Slide the window forward
        prev1 = current

    return prev1  # prev1 now holds dp[n]

# =============================================================================
# LINE BY LINE TRACE (Space-Optimized):
# n = 5
#
# prev2=1, prev1=1
#
# i=2: current = 1+1 = 2,  prev2=1, prev1=2
# i=3: current = 2+1 = 3,  prev2=2, prev1=3
# i=4: current = 3+2 = 5,  prev2=3, prev1=5
# i=5: current = 5+3 = 8,  prev2=5, prev1=8
#
# return prev1 = 8 ✓
# =============================================================================

# =============================================================================
# THE DP FRAMEWORK (apply to every DP problem):
#
# 1. IDENTIFY: Is this DP? (Optimal substructure + overlapping subproblems)
#    "Can I solve f(n) using f(smaller inputs)?"
#
# 2. DEFINE: What does dp[i] represent?
#    "dp[i] = number of ways to reach step i"
#
# 3. BASE CASE: What's the smallest input I know the answer to?
#    "dp[0] = 1, dp[1] = 1"
#
# 4. RECURRENCE: How does dp[i] relate to smaller values?
#    "dp[i] = dp[i-1] + dp[i-2]"
#
# 5. ANSWER: Which dp value is the final answer?
#    "dp[n]"
# =============================================================================

# =============================================================================
# TEST CASES
# =============================================================================
if __name__ == "__main__":
    test_cases = [
        (1, 1),
        (2, 2),
        (3, 3),
        (4, 5),
        (5, 8),
        (10, 89),
        (45, 1836311903),  # Large input — naive recursion would take forever!
    ]

    print("=" * 50)
    print("Climbing Stairs - Test Results")
    print("=" * 50)

    for n, expected in test_cases:
        result = climb_stairs(n)
        status = "✅ PASS" if result == expected else "❌ FAIL"
        print(f"{status} | n={n} | expected={expected} | got={result}")

# =============================================================================
# KEY INSIGHT:
# This problem IS Fibonacci with different base cases.
# The pattern: f(n) = f(n-1) + f(n-2) appears in many DP problems.
#
# DP Mastery Path:
# Easy:   Climbing Stairs, House Robber, Fibonacci
# Medium: Coin Change, Longest Common Subsequence, Unique Paths
# Hard:   Edit Distance, Burst Balloons, Regular Expression Matching
#
# COMPLEXITY SUMMARY:
# Naive Recursion: Time O(2^n), Space O(n)   ← Never use
# Memoization:     Time O(n),   Space O(n)   ← Good
# Tabulation:      Time O(n),   Space O(n)   ← Good
# Space-Optimized: Time O(n),   Space O(1)   ← Best!
# =============================================================================
