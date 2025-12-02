Here is the comprehensive **60-question** recursion practice set, structured by the four mastery phases.

**Global Rules:**
*   No `for` or `while` loops.
*   No built-in iterators or reducers (`sum`, `map`, `filter`, `reversed`, `max`, `min`).
*   Strict adherence to the specific recursion style requested for that section.

---

### **Part 1: Generic Recursion**
*Goal: Control flow, side effects (printing), and base cases.*

#### **Phase 1.1: Easy (Simple Counters)**
1.  **Count Up:** Write `print_up(n)` that prints numbers from `1` to `n`.
2.  **Count Down:** Write `print_down(n)` that prints numbers from `n` down to `0`.
3.  **Even Printer:** Write `print_evens(n)` that prints all even numbers from `2` to `n`.
4.  **String Repeater:** Write `repeat_msg(n, msg)` that prints the string `msg`, `n` times.
5.  **Blastoff:** Write `blastoff(n)` that prints `n` down to `1`, then prints "Blastoff!" at the end.

#### **Phase 1.2: Medium (List/String Traversal by Index)**
1.  **List Printer:** Write `print_list(lst, index)` that prints every item in a list from front to back.
2.  **Reverse List Printer:** Write `print_rev(lst, index)` that prints items from a list in reverse order (recurse first, print second).
3.  **Skip Printer:** Write `print_skip(lst, index)` that prints every second item in a list.
4.  **Spacer:** Write `print_spaced(s, index)` that prints a string with spaces between every character (e.g., "h e l l o").
5.  **Triangle Maker:** Write `print_triangle(n)` that prints `*` on the first line, `**` on the second, up to `n` stars.

#### **Phase 1.3: Hard (Complex Logic Sequences)**
1.  **The Collatz Path:** Write `collatz(n)` that prints the Collatz sequence for `n` ($n/2$ if even, $3n+1$ if odd) until it reaches 1.
2.  **Binary Printer:** Write `print_binary(n)` that prints the binary representation of `n` directly to the console (no string building).
3.  **Prime Factors:** Write `print_factors(n, divisor)` that prints the prime factors of `n`. Start `divisor` at 2.
4.  **Find and Stop:** Write `search_print(lst, target, index)` that prints elements until the `target` is found, then stops printing immediately.
5.  **Flatten Print:** Write `print_deep(nested_list)` that takes a list containing integers and other lists (e.g., `[1, [2, 3], 4]`) and prints every integer found in order.

---

### **Part 2: Parameterized Recursion**
*Goal: Passing state forward via arguments (Accumulators).*

#### **Phase 2.1: Easy (Basic Accumulation)**
1.  **Manual Length:** Write `len_acc(lst, count)` to return the length of a list.
2.  **Summation:** Write `sum_acc(n, total)` to return the sum of integers from 0 to `n`.
3.  **Factorial:** Write `fact_acc(n, result)` to calculate $n!$.
4.  **Product of List:** Write `mult_list(lst, current_prod)` to calculate the product of all numbers in a list.
5.  **Count Char:** Write `count_char(s, char, count)` to return how many times `char` appears in string `s`.

#### **Phase 2.2: Medium (List/String Manipulation)**
1.  **Is Palindrome:** Write `is_pal(s, left, right)` to check if a string is a palindrome using index pointers.
2.  **Reverse String Builder:** Write `rev_str(s, idx, result_str)` that builds a reversed version of `s` in the accumulator.
3.  **Linear Search:** Write `find_index(lst, target, idx)` that returns the index of `target` or -1 if not found.
4.  **Is Sorted:** Write `check_sorted(lst, idx)` that returns `True` if the list is sorted in ascending order, `False` otherwise.
5.  **Remove Vowels:** Write `strip_vowels(s, idx, new_s)` that returns a string with all vowels removed.

#### **Phase 2.3: Hard (Complex State Management)**
1.  **Decimal to Binary:** Write `to_bin(n, bin_str)` that converts decimal `n` to a binary string accumulator.
2.  **List Partition:** Write `partition(lst, threshold, lows, highs)` that splits a list into two accumulator lists: one for numbers `< threshold` and one for `> threshold`.
3.  **Run-Length Encode:** Write `encode(s, idx, current_char, count, result)` that compresses a string (e.g., "aaabb" -> "a3b2").
4.  **Flatten to List:** Write `flatten(nested_list, output_list)` that appends all integers from a nested structure into a single `output_list`.
5.  **Max & Min:** Write `find_min_max(lst, idx, current_min, current_max)` that finds both the minimum and maximum of a list in a single pass.

---

### **Part 3: Functional Recursion**
*Goal: Pure recursion. No state passing. Build result on return.*

#### **Phase 3.1: Easy (Math & Aggregation)**
1.  **Power:** Write `pow_func(base, exp)` to calculate $base^{exp}$.
2.  **Simple Sum:** Write `sum_list(lst)` that sums a list of integers.
3.  **Natural Sum:** Write `sum_nat(n)` that sums integers from 1 to `n`.
4.  **Bunny Ears:** Write `bunny_ears(n)`: If bunnies stand in a line, calculate the total ears (2 per bunny) recursively.
5.  **Count Occurrences:** Write `count_occur(lst, target)` that returns how many times `target` appears in `lst`.

#### **Phase 3.2: Medium (Transformation)**
1.  **Digit Sum:** Write `sum_digits(n)` that returns the sum of digits of integer `n`.
2.  **List Doubler:** Write `double_list(lst)` that takes a list `[1, 2]` and returns `[2, 4]` (creates a new list).
3.  **Filter Evens:** Write `only_evens(lst)` that returns a new list containing only the even numbers from the input.
4.  **String Reverser:** Write `str_rev_func(s)` that reverses a string using string slicing and concatenation.
5.  **GCD:** Write `gcd(a, b)` to find the Greatest Common Divisor using Euclid’s algorithm.

#### **Phase 3.3: Hard (Logic without State)**
1.  **Find Maximum:** Write `get_max(lst)` that returns the largest item in a list.
2.  **Merge Lists:** Write `merge_sorted(list1, list2)` that takes two sorted lists and returns one merged sorted list.
3.  **Deep Count:** Write `deep_count(nested_list)` that counts the total number of integers inside a nested list structure.
4.  **Insert Commas:** Write `format_commas(n)` that takes an integer (e.g., `1000000`) and returns a formatted string (e.g., `"1,000,000"`).
5.  **Replace Item:** Write `replace_all(lst, old, new)` that returns a new list where all instances of `old` are replaced by `new`.

---

### **Part 4: Multiple Recursion Calls**
*Goal: Branching logic, Tree structures, Divide & Conquer.*

#### **Phase 4.1: Easy (Branching Math)**
1.  **Fibonacci:** Write `fib(n)` to return the Nth Fibonacci number ($F_n = F_{n-1} + F_{n-2}$).
2.  **Tribonacci:** Write `trib(n)` where $T_n = T_{n-1} + T_{n-2} + T_{n-3}$.
3.  **Lucas Numbers:** Write `lucas(n)` (Similar to Fibonacci but starts with 2, 1).
4.  **Pascal's Value:** Write `pascal(row, col)` that returns the value at a specific position in Pascal's triangle.
5.  **Tree Nodes:** Write `perfect_tree_nodes(height)` that calculates nodes in a perfect binary tree ($Nodes = 1 + Left + Right$).

#### **Phase 4.2: Medium (Optimization & Pathfinding)**
1.  **Staircase Ways:** Write `stairs(n)` to count ways to climb `n` steps taking 1 or 2 at a time.
2.  **Staircase (1, 2, 3):** Write `stairs_3(n)` to count ways to climb `n` steps taking 1, 2, or 3 at a time.
3.  **Grid Traveler:** Write `grid_paths(m, n)` that returns the number of ways to move from top-left to bottom-right in an $m \times n$ grid (can only move Down or Right).
4.  **Binary Tree Height:** Given a node class with `.left` and `.right`, write `get_height(node)` to find the maximum depth.
5.  **Count Leaves:** Write `count_leaves(node)` to count how many nodes in a binary tree have no children.

#### **Phase 4.3: Hard (Combinatorics & Search)**
1.  **Subset Sum:** Write `has_sum(lst, target)` returns `True` if any subset of the list adds up to `target`.
2.  **Knapsack (Value):** Write `knapsack(weights, values, capacity, n)` to find the max value that fits in the capacity.
3.  **Permutations:** Write `get_perms(s)` that returns a list of all unique permutations of string `s`.
4.  **Edit Distance:** Write `levenshtein(s1, s2)` that counts the minimum edits (insert, delete, replace) to turn `s1` into `s2`.
5.  **Make Change:** Write `min_coins(coins, amount)` that returns the minimum number of coins needed to make `amount` (or -1 if impossible).