# =============================================================================
# PROBLEM: Best Time to Buy and Sell Stock
# LeetCode #121 | Difficulty: Easy | Topic: Sliding Window
# =============================================================================
#
# PROBLEM STATEMENT:
# You are given an array prices where prices[i] is the price of a stock on day i.
# You want to maximize profit by choosing ONE day to buy and ONE day to sell later.
# Return the maximum profit. If no profit is possible, return 0.
#
# Example 1: prices = [7, 1, 5, 3, 6, 4] → 5
#   Buy on day 2 (price=1), sell on day 5 (price=6) → profit = 6-1 = 5
#
# Example 2: prices = [7, 6, 4, 3, 1] → 0
#   Prices only go down → no profit possible
#
# CONSTRAINT: You must BUY before you SELL (can't time travel!)
#
# =============================================================================
# THE SLIDING WINDOW PATTERN:
#
# Sliding window maintains a "window" of elements with two pointers.
# Here: left = "buy day", right = "sell day"
#
#  [7, 1, 5, 3, 6, 4]
#      L  R              profit = 5-1 = 4
#      L     R           profit = 3-1 = 2
#      L        R        profit = 6-1 = 5  ← max!
#      L           R     profit = 4-1 = 3
#
# When to shrink window (move left):
#   When right price < left price (found a CHEAPER buy day!)
# =============================================================================

# -----------------------------------------------------------------------------
# APPROACH 1: BRUTE FORCE
# Time: O(n²) | Space: O(1)
# -----------------------------------------------------------------------------

def max_profit_brute(prices):
    max_profit = 0
    n = len(prices)

    for buy in range(n):
        for sell in range(buy + 1, n):  # sell must be AFTER buy
            profit = prices[sell] - prices[buy]
            max_profit = max(max_profit, profit)

    return max_profit

# -----------------------------------------------------------------------------
# APPROACH 2: SLIDING WINDOW / TWO POINTERS ← OPTIMAL
# Time: O(n) | Space: O(1)
# -----------------------------------------------------------------------------
# INTUITION:
# Walk through prices with two pointers: left (buy) and right (sell).
# - Keep track of the MINIMUM price seen so far (best buy day)
# - At each day, calculate profit if we sell today
# - Track maximum profit seen

def max_profit(prices):
    min_price = float('inf')  # Smallest buy price seen so far
    max_profit = 0             # Best profit seen so far

    for price in prices:
        # Is today's price cheaper than our current best buy day?
        if price < min_price:
            min_price = price  # Update best buy day (move left pointer here)

        else:
            # Calculate profit if we buy at min_price and sell today
            profit = price - min_price
            max_profit = max(max_profit, profit)

    return max_profit

# EVEN CLEANER version (same logic):
def max_profit_clean(prices):
    min_price = float('inf')
    max_profit = 0

    for price in prices:
        min_price = min(min_price, price)          # Always track cheapest
        max_profit = max(max_profit, price - min_price)  # Profit if sell today

    return max_profit

# =============================================================================
# LINE BY LINE TRACE:
# prices = [7, 1, 5, 3, 6, 4]
#
# min_price = inf, max_profit = 0
#
# price=7: 7 < inf → min_price=7,  profit=0,  max_profit=0
# price=1: 1 < 7  → min_price=1,  profit=0,  max_profit=0
# price=5: 5 > 1  → min_price=1,  profit=4,  max_profit=4
# price=3: 3 > 1  → min_price=1,  profit=2,  max_profit=4
# price=6: 6 > 1  → min_price=1,  profit=5,  max_profit=5  ← new max!
# price=4: 4 > 1  → min_price=1,  profit=3,  max_profit=5
#
# return 5 ✓
#
# prices = [7, 6, 4, 3, 1]
#
# min_price=inf, max_profit=0
# price=7: min=7,  profit=0, max=0
# price=6: min=6,  profit=0, max=0
# price=4: min=4,  profit=0, max=0
# price=3: min=3,  profit=0, max=0
# price=1: min=1,  profit=0, max=0
#
# return 0 ✓  (prices always go down, max_profit stays 0)
# =============================================================================

# =============================================================================
# SLIDING WINDOW PATTERN EXPLAINED:
#
# Classic sliding window:
# - Window defined by left and right pointers
# - Window EXPANDS by moving right pointer
# - Window SHRINKS by moving left pointer (when condition violated)
#
# In this problem:
# - "left" is implicitly the index of min_price
# - "right" is the current price we're considering selling at
# - We "move left" when we find a cheaper price (better buy day)
# - We always move right (we process each day once)
#
# This problem is a simplified sliding window because we don't
# need to maintain a full window — just track the minimum.
# =============================================================================

# =============================================================================
# TEST CASES
# =============================================================================
if __name__ == "__main__":
    test_cases = [
        ([7, 1, 5, 3, 6, 4], 5),
        ([7, 6, 4, 3, 1], 0),       # Only decreasing prices
        ([1, 2], 1),                 # Buy day 1, sell day 2
        ([2, 4, 1], 2),              # Buy at 2, sell at 4
        ([3, 3, 3], 0),              # Same price every day
        ([1], 0),                    # Only one day, can't trade
    ]

    print("=" * 50)
    print("Best Time to Buy/Sell Stock - Test Results")
    print("=" * 50)

    for prices, expected in test_cases:
        result = max_profit(prices)
        status = "✅ PASS" if result == expected else "❌ FAIL"
        print(f"{status} | prices={prices} | expected={expected} | got={result}")

# =============================================================================
# KEY INSIGHT:
# We track the MINIMUM seen so far to always know our best possible buy day.
# For each day, we ask: "If I sell today, what's my profit given the best buy?"
# One pass, no extra space needed.
#
# COMPLEXITY SUMMARY:
# Brute Force: Time O(n²), Space O(1)
# One Pass:    Time O(n),  Space O(1)
# =============================================================================
