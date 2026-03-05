# =============================================================================
# 📋 BLIND 75 — COMPLETE PROBLEM LIST
# This file lists all 75 problems organized by category.
# Each file follows the deep-explanation format shown in the examples.
# =============================================================================

BLIND_75 = {

    "01_arrays_hashing": [
        "01_contains_duplicate.py",         # ✅ Included
        "02_valid_anagram.py",              # ✅ Included
        "03_two_sum.py",                    # ✅ Included
        "04_group_anagrams.py",             # Sort-based grouping
        "05_top_k_frequent_elements.py",    # Bucket sort / heap
        "06_encode_decode_strings.py",      # String encoding trick
        "07_product_except_self.py",        # Prefix/suffix products
        "08_valid_sudoku.py",               # 2D hash set
        "09_longest_consecutive_sequence.py", # Set-based O(n)
    ],

    "02_two_pointers": [
        "01_valid_palindrome.py",           # ✅ Included
        "02_two_sum_ii.py",                 # Sorted array, two pointers
        "03_three_sum.py",                  # Sort + two pointers
        "04_container_with_most_water.py",  # Maximize area
        "05_trapping_rain_water.py",        # Hard — prefix max arrays
    ],

    "03_sliding_window": [
        "01_best_time_buy_sell_stock.py",   # ✅ Included
        "02_longest_substring_no_repeat.py", # Sliding window + set
        "03_longest_repeating_char_replacement.py", # Window + freq map
        "04_minimum_window_substring.py",   # Hard — two pointers + map
    ],

    "04_stack": [
        "01_valid_parentheses.py",          # Classic stack problem
        "02_min_stack.py",                  # Stack with O(1) min
        "03_reverse_polish_notation.py",    # Stack-based evaluation
        "04_generate_parentheses.py",       # Backtracking + stack
        "05_daily_temperatures.py",         # Monotonic stack
        "06_car_fleet.py",                  # Stack + sorting
        "07_largest_rectangle_histogram.py", # Hard monotonic stack
    ],

    "05_binary_search": [
        "01_binary_search.py",              # ✅ Included
        "02_search_2d_matrix.py",           # Treat matrix as 1D
        "03_koko_eating_bananas.py",        # Binary search on answer
        "04_find_min_rotated_sorted.py",    # Modified binary search
        "05_search_rotated_sorted.py",      # Two conditions
    ],

    "06_linked_list": [
        "01_reverse_linked_list.py",        # Iterative + recursive
        "02_merge_two_sorted_lists.py",     # Merge with dummy head
        "03_reorder_list.py",               # Find mid + reverse + merge
        "04_remove_nth_from_end.py",        # Two pointers, one pass
        "05_linked_list_cycle.py",          # Floyd's tortoise & hare
        "06_lru_cache.py",                  # Hard — OrderedDict
    ],

    "07_trees": [
        "01_invert_binary_tree.py",         # ✅ Included
        "02_max_depth_binary_tree.py",      # DFS, simple recursion
        "03_diameter_binary_tree.py",       # Max left+right depth
        "04_balanced_binary_tree.py",       # Check height at each node
        "05_same_tree.py",                  # Compare two trees
        "06_subtree_of_another.py",         # same_tree as subroutine
        "07_lowest_common_ancestor.py",     # BST property
        "08_bfs_level_order.py",            # BFS with queue
        "09_right_side_view.py",            # BFS last of each level
        "10_count_good_nodes.py",           # DFS with max tracking
        "11_validate_bst.py",               # Min/max bounds check
        "12_kth_smallest_bst.py",           # Inorder traversal
        "13_construct_from_preorder_inorder.py", # Divide & conquer
    ],

    "08_tries": [
        "01_implement_trie.py",             # Build the trie structure
        "02_design_add_search_words.py",    # DFS with wildcards
        "03_word_search_ii.py",             # Hard — trie + backtracking
    ],

    "09_heap_priority_queue": [
        "01_kth_largest_element.py",        # Min-heap of size k
        "02_last_stone_weight.py",          # Max-heap simulation
        "03_k_closest_points_to_origin.py", # Heap with custom key
        "04_task_scheduler.py",             # Greedy + heap
        "05_design_twitter.py",             # k-way merge with heap
        "06_find_median_data_stream.py",    # Hard — two heaps
    ],

    "10_backtracking": [
        "01_subsets.py",                    # Include/exclude pattern
        "02_combination_sum.py",            # Repeat allowed
        "03_combination_sum_ii.py",         # No repeat, skip dupes
        "04_permutations.py",               # Swap-based backtracking
        "05_subsets_ii.py",                 # With duplicates
        "06_word_search.py",                # DFS on 2D grid
        "07_palindrome_partitioning.py",    # Check + split
        "08_letter_combinations_phone.py",  # Digit to letters
        "09_n_queens.py",                   # Hard placement problem
    ],

    "11_graphs": [
        "01_number_of_islands.py",          # DFS/BFS flood fill
        "02_max_area_of_island.py",         # DFS with area count
        "03_clone_graph.py",                # DFS + hash map
        "04_walls_and_gates.py",            # Multi-source BFS
        "05_rotting_oranges.py",            # Multi-source BFS
        "06_pacific_atlantic_waterflow.py", # Two BFS from edges
        "07_course_schedule.py",            # Cycle detection (DFS)
        "08_course_schedule_ii.py",         # Topological sort
        "09_redundant_connection.py",       # Union-Find
        "10_word_ladder.py",                # Hard — BFS shortest path
    ],

    "12_advanced_graphs": [
        "01_reconstruct_itinerary.py",      # Hierholzer's algorithm
        "02_min_cost_connect_points.py",    # Prim's MST
        "03_network_delay_time.py",         # Dijkstra's algorithm
        "04_swim_in_rising_water.py",       # Dijkstra variant
        "05_alien_dictionary.py",           # Topological sort
        "06_cheapest_flights_k_stops.py",   # Bellman-Ford
    ],

    "13_1d_dynamic_programming": [
        "01_climbing_stairs.py",            # ✅ Included
        "02_min_cost_climbing_stairs.py",   # Same pattern + cost
        "03_house_robber.py",               # Can't rob adjacent
        "04_house_robber_ii.py",            # Circular houses
        "05_longest_palindromic_substring.py", # Expand around center
        "06_palindromic_substrings.py",     # Count palindromes
        "07_decode_ways.py",                # String decoding count
        "08_coin_change.py",                # Classic unbounded knapsack
        "09_max_product_subarray.py",       # Track min AND max
        "10_word_break.py",                 # DP + set lookup
        "11_longest_increasing_subsequence.py", # Patience sorting
        "12_partition_equal_subset_sum.py", # 0/1 knapsack
    ],

    "14_2d_dynamic_programming": [
        "01_unique_paths.py",               # Grid DP
        "02_longest_common_subsequence.py", # Classic 2D DP
        "03_best_time_buy_sell_iii.py",     # At most 2 transactions
        "04_best_time_buy_sell_iv.py",      # At most k transactions
        "05_edit_distance.py",              # Hard classic
        "06_interleaving_string.py",        # 2D DP boolean
        "07_longest_increasing_path.py",    # DFS + memoization on grid
        "08_distinct_subsequences.py",      # Count subsequences
        "09_burst_balloons.py",             # Hard interval DP
        "10_regular_expression_matching.py", # Hard string DP
    ],

    "15_greedy": [
        "01_max_subarray.py",               # Kadane's algorithm
        "02_jump_game.py",                  # Can we reach end?
        "03_jump_game_ii.py",               # Min jumps to reach end
        "04_gas_station.py",                # Circular greedy
        "05_hand_of_straights.py",          # Greedy grouping
        "06_merge_triplets.py",             # Greedy selection
        "07_partition_labels.py",           # Last occurrence tracking
        "08_valid_parenthesis_string.py",   # Range tracking
    ],

    "16_intervals": [
        "01_insert_interval.py",            # Merge while inserting
        "02_merge_intervals.py",            # Sort then merge
        "03_non_overlapping_intervals.py",  # Greedy removal
        "04_meeting_rooms.py",              # Earliest end time
        "05_meeting_rooms_ii.py",           # Min rooms needed
    ],

    "17_math_geometry": [
        "01_rotate_image.py",               # Transpose + reverse
        "02_spiral_matrix.py",              # Layer by layer
        "03_set_matrix_zeroes.py",          # In-place marking
        "04_happy_number.py",               # Cycle detection
        "05_plus_one.py",                   # Array carry
        "06_pow_x_n.py",                    # Fast exponentiation
        "07_multiply_strings.py",           # Grade school multiply
        "08_detect_squares.py",             # Coordinate geometry
    ],

    "18_bit_manipulation": [
        "01_single_number.py",              # XOR trick
        "02_number_of_1_bits.py",           # Brian Kernighan's algo
        "03_counting_bits.py",              # DP with bits
        "04_reverse_bits.py",               # Bit shifting
        "05_missing_number.py",             # XOR or Gauss formula
        "06_sum_of_two_integers.py",        # Add without + operator
        "07_reverse_integer.py",            # Overflow handling
    ]
}

# =============================================================================
# 📊 STUDY STATS
# =============================================================================

total = sum(len(v) for v in BLIND_75.values())
print(f"Total problems: {total}")
print(f"Categories: {len(BLIND_75)}")

for category, problems in BLIND_75.items():
    print(f"\n{category}: {len(problems)} problems")
    for p in problems:
        status = "✅" if "✅" in p else "  "
        print(f"  {status} {p.replace('.py', '').replace('_', ' ').title()}")
