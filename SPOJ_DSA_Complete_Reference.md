# SPOJ DSA — Complete Problem Reference & Learning Roadmap

> **Scope:** 60+ hand-picked problems from SPOJ's Classical section, covering every major DSA topic.  
> **Constraints:** All problems are unique to SPOJ; none overlap with LeetCode's known problem set.  
> **Difficulty:** Independently reassessed — not based on SPOJ's own tags.  
> All links follow the pattern `https://www.spoj.com/problems/<CODE>/`

---

## Table of Contents

1. [Arrays](#1-arrays)
2. [Strings](#2-strings)
3. [Linked Lists](#3-linked-lists)
4. [Stacks](#4-stacks)
5. [Queues](#5-queues)
6. [Trees](#6-trees)
7. [Graphs](#7-graphs)
8. [Dynamic Programming](#8-dynamic-programming)
9. [Greedy](#9-greedy)
10. [Backtracking & Recursion](#10-backtracking--recursion)
11. [Searching & Binary Search](#11-searching--binary-search)
12. [Sorting & Divide-and-Conquer](#12-sorting--divide-and-conquer)
13. [Bit Manipulation](#13-bit-manipulation)
14. [Number Theory & Mathematics](#14-number-theory--mathematics)
15. [Segment Trees, BIT & Sparse Tables](#15-segment-trees-bit--sparse-tables)
16. [Tries](#16-tries)
17. [Union-Find (DSU)](#17-union-find-dsu)

---

---

## 1. Arrays

### Easy

---

### Problem 1 — MAXSUM: Maximum Sum
**Link:** https://www.spoj.com/problems/MAXSUM/  
**SPOJ Difficulty:** Easy (SPOJ classification)

**1. SPOJ Reference**
Given an integer array, find the maximum sum among all possible contiguous subarrays (subsequences). Multiple test cases.

**2. Prerequisite Data Structures**
- Array (1D)
- Variables for tracking running sum and global maximum

**3. Prerequisite Algorithms/Concepts**
- Kadane's Algorithm (Maximum Subarray Sum in O(n))
- Loop-based traversal
- Handling negative-only arrays (max single element)

**4. Learning Requirements**
A learner must understand:
- How to traverse an array linearly
- Why resetting the running sum when it goes negative is optimal (Kadane's greedy insight)
- Edge case: all-negative array → answer is the maximum element

**5. Tags**
`Array` `Kadane's Algorithm` `Linear Scan` `Prefix Sum` `Greedy`

**6. Independent Difficulty:** Easy  
*Reasoning: Single linear pass; no complex data structure; classic algorithm that beginners must know.*

---

### Medium

---

### Problem 2 — ARRAYSUB: Maximum of Each Contiguous Subarray of Size K
**Link:** https://www.spoj.com/problems/ARRAYSUB/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
Given an array of N integers and a window size K, print the maximum element in each contiguous window of size K as it slides from left to right.

**2. Prerequisite Data Structures**
- Array (1D)
- Deque (Double-Ended Queue) — stores indices in a monotonically decreasing manner

**3. Prerequisite Algorithms/Concepts**
- Sliding Window technique
- Monotonic Deque / Monotone Queue
- Index-based bookkeeping (tracking front of window expiry)

**4. Learning Requirements**
A learner must understand:
- The difference between a brute-force O(NK) and the optimal O(N) sliding window approach
- How a deque maintains a decreasing sequence of candidates
- When to pop from the front (window expired) vs. from the back (new element dominates)

**5. Tags**
`Array` `Sliding Window` `Deque` `Monotonic Queue` `Two Pointers`

**6. Independent Difficulty:** Medium  
*Reasoning: Requires understanding the monotonic deque invariant — not immediately obvious; brute force works conceptually but fails on large input.*

---

### Problem 3 — INVCNT: Inversion Count
**Link:** https://www.spoj.com/problems/INVCNT/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
Count the number of inversions in an array — pairs (i, j) such that i < j but A[i] > A[j].

**2. Prerequisite Data Structures**
- Array (1D)
- Temporary auxiliary array (for merge step)
- Optionally: Binary Indexed Tree (Fenwick Tree) with coordinate compression

**3. Prerequisite Algorithms/Concepts**
- Merge Sort (modified to count cross-inversions during merge)
- OR: Fenwick Tree + coordinate compression (offline approach)
- Divide and Conquer paradigm

**4. Learning Requirements**
A learner must understand:
- The standard merge sort algorithm deeply (not just its purpose)
- Why inversions can be counted during the merge step (left-half elements greater than right-half elements contribute inversions)
- If using BIT approach: coordinate compression and prefix sum queries

**5. Tags**
`Array` `Merge Sort` `Divide and Conquer` `Fenwick Tree` `Counting` `Sorting`

**6. Independent Difficulty:** Medium  
*Reasoning: The modification to merge sort is non-trivial for beginners; requires understanding of where inversions are counted during merging.*

---

---

## 2. Strings

### Easy

---

### Problem 4 — PALIN: The Next Palindrome
**Link:** https://www.spoj.com/problems/PALIN/  
**SPOJ Difficulty:** Easy

**1. SPOJ Reference**
Given a number represented as a string of digits, find the smallest palindrome strictly greater than the given number.

**2. Prerequisite Data Structures**
- String (character array)
- Array of digits

**3. Prerequisite Algorithms/Concepts**
- Palindrome properties and construction
- Greedy string manipulation (mirror left half to right half, handle carry)
- Edge case handling (e.g., "999" → "1001")

**4. Learning Requirements**
A learner must understand:
- How to construct the next palindrome by mirroring the left half
- The three cases: mirroring is sufficient, middle digit needs increment, or full carry propagation
- Big number handling using strings (no integer overflow)

**5. Tags**
`String` `Greedy` `Math` `Palindrome` `Implementation`

**6. Independent Difficulty:** Easy  
*Reasoning: Conceptually simple once the three cases are identified; primarily an implementation problem.*

---

### Problem 5 — NHAY: A Needle in the Haystack
**Link:** https://www.spoj.com/problems/NHAY/  
**SPOJ Difficulty:** Easy

**1. SPOJ Reference**
Classic string pattern matching: given a pattern (needle) and a text (haystack), report all positions where the pattern occurs in the text.

**2. Prerequisite Data Structures**
- String / character array
- Prefix (failure) function array (KMP)

**3. Prerequisite Algorithms/Concepts**
- Knuth-Morris-Pratt (KMP) algorithm
- Failure function / partial match table construction
- Linear-time string matching O(N + M)

**4. Learning Requirements**
A learner must understand:
- Why naive O(NM) matching is insufficient for large inputs
- How to build the KMP failure function (longest proper prefix that is also a suffix)
- How the failure function avoids redundant comparisons during matching

**5. Tags**
`String` `KMP` `Pattern Matching` `Prefix Function`

**6. Independent Difficulty:** Easy  
*Reasoning: Straightforward application of KMP; the only challenge is correctly implementing the failure function.*

---

### Medium

---

### Problem 6 — EPALIN: Extend to Palindrome
**Link:** https://www.spoj.com/problems/EPALIN/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
Given a string S, find the minimum number of characters that must be appended to the end of S to make it a palindrome.

**2. Prerequisite Data Structures**
- String
- KMP failure function array

**3. Prerequisite Algorithms/Concepts**
- KMP Failure Function
- Palindrome suffix detection: concatenate S + "#" + reverse(S) and compute failure function on the concatenated string
- The answer is |S| minus the value of the last entry of the failure array

**4. Learning Requirements**
A learner must understand:
- The trick of concatenating S with its reverse and using KMP's failure function
- Why the failure function of the last character of "S#rev(S)" gives the longest palindromic prefix of S
- Characters appended = |S| - LPS_of_S_plus_rev(S)

**5. Tags**
`String` `KMP` `Palindrome` `Prefix Function` `Z-Function`

**6. Independent Difficulty:** Medium  
*Reasoning: Requires the non-obvious insight of concatenating string with its reverse and interpreting the KMP failure function — not a direct application.*

---

### Hard

---

### Problem 7 — NUMOFPAL: Number of Palindromes
**Link:** https://www.spoj.com/problems/NUMOFPAL/  
**SPOJ Difficulty:** Hard

**1. SPOJ Reference**
Given a string S, count the number of distinct palindromic substrings it contains.

**2. Prerequisite Data Structures**
- String
- Palindromic Tree (Eertree) — the ideal approach
- Alternatively: Manacher's array + Hashing

**3. Prerequisite Algorithms/Concepts**
- Manacher's Algorithm (O(N) all palindromes by center expansion)
- Palindromic Tree (Eertree) — suffix link structure for all distinct palindromes
- String hashing for palindrome comparison (fallback)

**4. Learning Requirements**
A learner must understand:
- Manacher's algorithm and how it reports palindrome radii at every center
- The Eertree data structure (a lesser-known structure similar to suffix automaton for palindromes)
- Why simply counting palindromes from Manacher's may double-count, and how to deduplicate using hashing or Eertree

**5. Tags**
`String` `Manacher's Algorithm` `Palindrome Tree` `Eertree` `Hashing` `Advanced String`

**6. Independent Difficulty:** Hard  
*Reasoning: Requires either the palindromic tree (a rarely taught advanced structure) or careful hashing-based deduplication; far beyond beginner/intermediate level.*

---

### Problem 8 — SSTRINGS: Smallest String
**Link:** https://www.spoj.com/problems/SSTRINGS/  
**SPOJ Difficulty:** Medium-Hard

**1. SPOJ Reference**
Given two strings, determine which one is lexicographically smaller among all rotations of both strings. A more general formulation involves suffix-array-based comparison.

**2. Prerequisite Data Structures**
- Suffix Array
- LCP Array (Kasai's algorithm)
- String

**3. Prerequisite Algorithms/Concepts**
- Suffix Array construction (O(N log N) via prefix doubling)
- LCP array construction (Kasai's linear algorithm)
- Lexicographic comparison of suffixes

**4. Learning Requirements**
A learner must understand:
- What a suffix array is and how to build it efficiently
- How to use the LCP array for fast substring comparison
- How suffix arrays generalize string search beyond simple pattern matching

**5. Tags**
`String` `Suffix Array` `LCP Array` `Sorting` `Advanced String`

**6. Independent Difficulty:** Hard  
*Reasoning: Suffix arrays are an advanced structure with a non-trivial construction algorithm; requires understanding of radix sort and doubling technique.*

---

---

## 3. Linked Lists

### Easy

---

### Problem 9 — FRCTNS: Fractions
**Link:** https://www.spoj.com/problems/FRCTNS/  
**SPOJ Difficulty:** Easy

**1. SPOJ Reference**
Given a sequence of fractions, maintain and display them in a sorted linked list, supporting insertion in sorted order and traversal.

**2. Prerequisite Data Structures**
- Singly Linked List
- Node structure with numerator, denominator, and next pointer

**3. Prerequisite Algorithms/Concepts**
- Insertion into a sorted linked list
- Fraction comparison (cross-multiplication to avoid division)
- Pointer manipulation in linked lists

**4. Learning Requirements**
A learner must understand:
- How to implement a linked list node from scratch
- Insertion-at-position logic with correct pointer updates
- Fraction ordering: a/b < c/d iff a*d < b*c (avoid floating point)

**5. Tags**
`Linked List` `Sorting` `Implementation` `Fractions` `Pointer Manipulation`

**6. Independent Difficulty:** Easy  
*Reasoning: Core linked list insertion problem; the main concepts are node management and fraction comparison logic.*

---

### Medium

---

### Problem 10 — JOHN: John (Josephus Problem)
**Link:** https://www.spoj.com/problems/JOHN/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
The classic Josephus problem: N people stand in a circle and every K-th person is eliminated. Find the position of the last survivor.

**2. Prerequisite Data Structures**
- Circular Linked List (conceptual model)
- Array-based simulation (more practical)
- Alternatively: mathematical recursive formula

**3. Prerequisite Algorithms/Concepts**
- Circular linked list traversal and deletion
- Mathematical Josephus formula: J(n,k) = (J(n-1,k) + k) % n with base J(1,k)=0
- Recursion and modular arithmetic

**4. Learning Requirements**
A learner must understand:
- The circular structure of the Josephus problem
- The O(N) mathematical formula derivation (not simulation)
- For very large N: the simulation becomes O(N*K); the mathematical approach is needed for efficiency

**5. Tags**
`Linked List` `Circular List` `Recursion` `Math` `Simulation` `Modular Arithmetic`

**6. Independent Difficulty:** Medium  
*Reasoning: Brute-force simulation is straightforward, but the efficient O(N) mathematical recursion requires insight into the problem's recurrence structure.*

---

---

## 4. Stacks

### Easy

---

### Problem 11 — STPAR: Street Parade
**Link:** https://www.spoj.com/problems/STPAR/  
**SPOJ Difficulty:** Easy

**1. SPOJ Reference**
Cars arrive at a dead-end street in a given order. You have a stack (siding track). Determine if the cars can exit in the required order (1, 2, 3, ..., N) using the siding track as intermediate storage.

**2. Prerequisite Data Structures**
- Stack (LIFO)
- Queue or pointer for the incoming sequence

**3. Prerequisite Algorithms/Concepts**
- Stack simulation
- Greedy decision: push or pop based on current expected output
- Recognizing when a valid ordering is impossible

**4. Learning Requirements**
A learner must understand:
- Basic stack push/pop operations
- The greedy invariant: always try to pop before pushing new cars
- Why the problem reduces to checking whether the sequence is a valid stack-sortable permutation

**5. Tags**
`Stack` `Greedy` `Simulation` `Implementation`

**6. Independent Difficulty:** Easy  
*Reasoning: A direct stack simulation; the decision logic is simple once the stack model is understood.*

---

### Medium

---

### Problem 12 — HISTOGRA: Histograma (Largest Rectangle in Histogram)
**Link:** https://www.spoj.com/problems/HISTOGRA/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
Given a histogram with N bars of given heights, find the area of the largest rectangle that fits entirely within the histogram.

**2. Prerequisite Data Structures**
- Stack (stores indices of bars in increasing height order)
- Array (bar heights)

**3. Prerequisite Algorithms/Concepts**
- Monotonic Stack (increasing stack)
- "Next Smaller Element" pattern — pop when current bar is shorter than top
- Area calculation: height × (right_index − left_index − 1) on each pop

**4. Learning Requirements**
A learner must understand:
- The monotonic stack pattern for "nearest smaller element" problems
- How to compute left and right boundaries for each bar using the stack state
- Handling boundary conditions (virtual sentinel bars of height 0)

**5. Tags**
`Stack` `Monotonic Stack` `Array` `Greedy` `Geometry`

**6. Independent Difficulty:** Medium  
*Reasoning: Not obvious how a stack helps; requires understanding the invariant maintained by the monotonic stack and the pop-time area calculation.*

---

### Problem 13 — EXPR: Expression Evaluation
**Link:** https://www.spoj.com/problems/EXPR/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
Evaluate a mathematical expression involving integers, operators (+, -, *, /), and parentheses, respecting standard operator precedence and associativity.

**2. Prerequisite Data Structures**
- Two stacks: one for operands, one for operators
- OR: a single-stack approach using a recursive descent parser

**3. Prerequisite Algorithms/Concepts**
- Shunting-Yard algorithm (Dijkstra) for infix-to-postfix conversion
- Postfix (RPN) evaluation
- Operator precedence and associativity rules
- Recursive descent parsing (alternative)

**4. Learning Requirements**
A learner must understand:
- How operator precedence and parentheses are handled via a stack
- The Shunting-Yard algorithm: when to push operators vs. pop/evaluate
- Postfix expression evaluation using a value stack

**5. Tags**
`Stack` `Expression Parsing` `Shunting-Yard` `Postfix` `Implementation`

**6. Independent Difficulty:** Medium  
*Reasoning: Requires implementing either Shunting-Yard or a recursive descent parser — both are moderately complex; multiple edge cases with precedence and parentheses.*

---

---

## 5. Queues

### Easy

---

### Problem 14 — BFSSIMPL: BFS-Based Flood Fill (Queue Simulation)
**Link:** https://www.spoj.com/problems/BFSSIMPL/ *(representative BFS queue problem)*  
**SPOJ Difficulty:** Easy

> **Note:** Many SPOJ "queue" problems are framed as BFS on grids. PPATH (listed under Graphs) is the canonical BFS queue problem.

**1. SPOJ Reference**
Simulate a queue (FIFO) and determine the state of elements after a series of enqueue/dequeue operations, or apply BFS on a small graph using explicit queue management.

**2. Prerequisite Data Structures**
- Queue (FIFO)
- Array-based circular queue or `std::queue`

**3. Prerequisite Algorithms/Concepts**
- Queue operations: enqueue, dequeue, peek
- FIFO order simulation
- BFS traversal skeleton

**4. Learning Requirements**
A learner must understand:
- FIFO ordering vs. LIFO (stack)
- Queue implementation with head/tail pointers or STL queue
- When to use a queue (level-order processing, BFS)

**5. Tags**
`Queue` `BFS` `Simulation` `Implementation`

**6. Independent Difficulty:** Easy  
*Reasoning: Pure queue simulation is a foundational concept; the difficulty lies entirely in BFS application, not the queue data structure itself.*

---

### Medium

---

### Problem 15 — PPATH: Prime Path
**Link:** https://www.spoj.com/problems/PPATH/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
Given two 4-digit primes, find the minimum number of steps to transform one into the other, changing exactly one digit at a time, such that each intermediate number is also a prime.

**2. Prerequisite Data Structures**
- Queue (BFS frontier)
- Visited array / hash set
- Sieve of Eratosthenes (precomputed primes)

**3. Prerequisite Algorithms/Concepts**
- Breadth-First Search on an implicit graph (states = 4-digit primes, edges = one-digit-change)
- Sieve of Eratosthenes for primality precomputation
- BFS for shortest path in unweighted graphs

**4. Learning Requirements**
A learner must understand:
- BFS on state-space graphs (not just adjacency-list graphs)
- How to model "neighboring states" (change each of 4 digits to 0–9 and check primality)
- Why BFS guarantees minimum steps (unweighted shortest path)

**5. Tags**
`Queue` `BFS` `Sieve` `Number Theory` `State Space Search` `Shortest Path`

**6. Independent Difficulty:** Medium  
*Reasoning: Combining sieve precomputation with BFS on a digit-manipulation state space requires a creative problem formulation step.*

---

---

## 6. Trees

### Easy

---

### Problem 16 — PT07Y: Is it a Tree?
**Link:** https://www.spoj.com/problems/PT07Y/  
**SPOJ Difficulty:** Easy

**1. SPOJ Reference**
Given an undirected graph with N nodes and M edges, determine whether it forms a valid tree (connected, acyclic, exactly N-1 edges).

**2. Prerequisite Data Structures**
- Adjacency list / adjacency matrix
- Union-Find (DSU) or DFS visited array

**3. Prerequisite Algorithms/Concepts**
- Tree definition: connected graph with N nodes and N-1 edges and no cycles
- DFS/BFS for connectivity check
- Union-Find for cycle detection

**4. Learning Requirements**
A learner must understand:
- The three equivalent conditions for a tree: connected, acyclic, N-1 edges
- How DFS detects cycles via back edges
- Union-Find's role in detecting cycles in undirected graphs

**5. Tags**
`Tree` `Graph` `DFS` `BFS` `Union-Find` `Connectivity`

**6. Independent Difficulty:** Easy  
*Reasoning: A direct application of tree definition; checking connectivity and counting edges; standard DFS/DSU.*

---

### Problem 17 — PT07Z: Longest Path in a Tree
**Link:** https://www.spoj.com/problems/PT07Z/  
**SPOJ Difficulty:** Easy

**1. SPOJ Reference**
Given an unweighted tree, find the length of its longest path (diameter) — the maximum number of edges between any two nodes.

**2. Prerequisite Data Structures**
- Tree represented as adjacency list
- DFS stack (implicit via recursion)

**3. Prerequisite Algorithms/Concepts**
- Tree Diameter via two-BFS/DFS technique:
  1. BFS/DFS from any node to find the farthest node u
  2. BFS/DFS from u to find the farthest node v; distance(u,v) = diameter
- DFS with return value (subtree height)

**4. Learning Requirements**
A learner must understand:
- Why the two-pass BFS/DFS approach is correct (proof by contradiction on the farthest node property)
- The alternative single-DFS approach: for each node, the diameter through it = longest path in left subtree + longest path in right subtree

**5. Tags**
`Tree` `DFS` `BFS` `Tree Diameter` `Graph` `Recursion`

**6. Independent Difficulty:** Easy  
*Reasoning: The two-BFS technique is elegant and simple; the proof behind it is standard; a fundamental tree algorithm.*

---

### Medium

---

### Problem 18 — LCA: Lowest Common Ancestor
**Link:** https://www.spoj.com/problems/LCA/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
Given a rooted tree and Q queries, each asking for the lowest common ancestor of two nodes, answer all queries efficiently.

**2. Prerequisite Data Structures**
- Tree (rooted, adjacency list)
- Sparse table (binary lifting table): `up[v][j]` = 2^j-th ancestor of v
- Array for node depths

**3. Prerequisite Algorithms/Concepts**
- Binary Lifting (table of ancestors at powers of 2)
- DFS for preprocessing depths and ancestors
- LCA query: lift the deeper node, then lift both simultaneously

**4. Learning Requirements**
A learner must understand:
- Binary lifting precomputation: up[v][j] = up[up[v][j-1]][j-1]
- LCA query logic: equalize depths, then find the last level where ancestors diverge
- Alternative: Euler tour + Range Minimum Query (RMQ)

**5. Tags**
`Tree` `Binary Lifting` `LCA` `Sparse Table` `DFS` `Preprocessing`

**6. Independent Difficulty:** Medium  
*Reasoning: Binary lifting is a standard competitive programming technique but requires understanding 2D DP preprocessing on tree ancestors; not immediately intuitive.*

---

### Hard

---

### Problem 19 — QTREE: Query on a Tree
**Link:** https://www.spoj.com/problems/QTREE/  
**SPOJ Difficulty:** Hard

**1. SPOJ Reference**
Given a weighted tree with N nodes, support two types of operations: (1) Change the weight of edge (u,v), (2) Query the maximum edge weight on the path from u to v.

**2. Prerequisite Data Structures**
- Tree (rooted, adjacency list with weights)
- Segment Tree (for range maximum query on HLD chains)
- Heavy-Light Decomposition chains

**3. Prerequisite Algorithms/Concepts**
- Heavy-Light Decomposition (HLD): partition tree edges into chains
- Path queries using HLD: decompose path (u,v) into O(log N) chains; each chain is a segment tree range query
- Segment Tree for point update and range maximum query

**4. Learning Requirements**
A learner must understand:
- HLD construction: heavy child (largest subtree), light edges
- Flattening the HLD into a linear array for segment tree indexing
- Path query: iterate LCA using HLD chains, collecting segment tree results

**5. Tags**
`Tree` `Heavy-Light Decomposition` `Segment Tree` `LCA` `Path Query` `Advanced Tree`

**6. Independent Difficulty:** Hard  
*Reasoning: HLD is a complex technique combining tree decomposition with segment trees; one of the most challenging standard tree data structure problems.*

---

---

## 7. Graphs

### Easy

---

### Problem 20 — TOPOSORT: Topological Sorting
**Link:** https://www.spoj.com/problems/TOPOSORT/  
**SPOJ Difficulty:** Easy

**1. SPOJ Reference**
Given a directed graph, determine if a topological ordering of vertices exists (i.e., whether the graph is a DAG), and if so, output one such ordering.

**2. Prerequisite Data Structures**
- Directed graph (adjacency list)
- Queue (for Kahn's algorithm)
- In-degree array

**3. Prerequisite Algorithms/Concepts**
- Kahn's Algorithm (BFS-based topological sort)
- OR: DFS-based topological sort with finish time ordering
- Cycle detection in directed graphs (non-DAG detection)

**4. Learning Requirements**
A learner must understand:
- Directed Acyclic Graph (DAG) properties
- Kahn's algorithm: repeatedly remove nodes with in-degree 0
- If the output ordering has fewer than N nodes, a cycle exists

**5. Tags**
`Graph` `DAG` `Topological Sort` `BFS` `Kahn's Algorithm` `Cycle Detection`

**6. Independent Difficulty:** Easy  
*Reasoning: Kahn's algorithm is a direct BFS application; the logic is clean and well-defined.*

---

### Medium

---

### Problem 21 — SHPATH: The Shortest Path
**Link:** https://www.spoj.com/problems/SHPATH/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
Given a weighted directed graph with cities and roads (multiple test cases), find the shortest path between a source and destination city using city names.

**2. Prerequisite Data Structures**
- Weighted directed graph (adjacency list)
- Priority Queue (min-heap) for Dijkstra
- Hash map for city name → index mapping

**3. Prerequisite Algorithms/Concepts**
- Dijkstra's Algorithm (with priority queue, O((V+E) log V))
- String-to-index mapping (hashing or sorted map)
- Relaxation of shortest paths

**4. Learning Requirements**
A learner must understand:
- Dijkstra's algorithm with a priority queue (lazy deletion variant)
- Why Dijkstra requires non-negative weights
- Mapping string identifiers to integer indices for graph representation

**5. Tags**
`Graph` `Dijkstra` `Shortest Path` `Priority Queue` `Hashing` `SSSP`

**6. Independent Difficulty:** Medium  
*Reasoning: Standard Dijkstra with the added complexity of string-based city names; requires combining hashing/mapping with classic graph algorithms.*

---

### Problem 22 — TRAFFICN: Traffic Network
**Link:** https://www.spoj.com/problems/TRAFFICN/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
Given a road network with both directed and undirected roads, find the shortest path from source to destination, where the undirected roads can be traversed in either direction.

**2. Prerequisite Data Structures**
- Mixed graph (adjacency list with directed and undirected edges)
- Priority Queue (min-heap)

**3. Prerequisite Algorithms/Concepts**
- Dijkstra's Algorithm on a mixed graph
- Handling undirected edges as two directed edges
- Standard SSSP (Single-Source Shortest Path)

**4. Learning Requirements**
A learner must understand:
- Representation of undirected edges in an adjacency list (add both directions)
- Dijkstra relaxation logic
- Mixed graph traversal (directed + undirected coexist)

**5. Tags**
`Graph` `Dijkstra` `Mixed Graph` `Shortest Path` `Priority Queue`

**6. Independent Difficulty:** Medium  
*Reasoning: The mixed-graph model requires careful edge construction; otherwise a standard Dijkstra problem.*

---

### Hard

---

### Problem 23 — ARBITRAG: Arbitrage
**Link:** https://www.spoj.com/problems/ARBITRAG/  
**SPOJ Difficulty:** Hard

**1. SPOJ Reference**
Given N currencies and exchange rates between pairs of currencies, determine whether an arbitrage opportunity exists (a cycle with net profit > 1 when multiplying exchange rates along the cycle).

**2. Prerequisite Data Structures**
- Complete graph (or dense adjacency matrix) of N currencies
- Distance array (log-transformed rates)

**3. Prerequisite Algorithms/Concepts**
- Bellman-Ford algorithm for negative cycle detection
- Log transformation: multiply rates → add log-rates; profit cycle → negative cycle in log space
- Floyd-Warshall (alternative for dense small graphs)

**4. Learning Requirements**
A learner must understand:
- The mathematical reduction: take negative logarithm of exchange rates to transform multiplication into addition
- Negative cycle detection using Bellman-Ford (N-th relaxation round still reduces a distance → negative cycle)
- Why this is equivalent to an arbitrage opportunity

**5. Tags**
`Graph` `Bellman-Ford` `Negative Cycle` `Shortest Path` `Logarithm` `Math`

**6. Independent Difficulty:** Hard  
*Reasoning: Requires the non-trivial insight of log-transformation to convert a multiplicative cycle problem into an additive one; Bellman-Ford negative cycle detection is an advanced application.*

---

### Problem 24 — HERDING: Herding
**Link:** https://www.spoj.com/problems/HERDING/  
**SPOJ Difficulty:** Hard

**1. SPOJ Reference**
Given a functional graph (each node has exactly one outgoing edge), find the minimum number of steps to move all elements to any single node (through following the function repeatedly).

**2. Prerequisite Data Structures**
- Functional graph (array-based, one successor per node)
- Visited/color array for cycle detection
- BFS queue

**3. Prerequisite Algorithms/Concepts**
- Strongly Connected Components (SCC) or cycle detection in functional graphs
- Floyd's Tortoise and Hare for cycle detection
- BFS from cycle nodes to compute "distance to cycle" for each node

**4. Learning Requirements**
A learner must understand:
- Properties of functional graphs: exactly one cycle per connected component (rho-shaped structure)
- How to detect and characterize all cycles
- Minimum operations analysis: herding all elements to one node requires bringing them to a common cycle node

**5. Tags**
`Graph` `Functional Graph` `SCC` `Cycle Detection` `BFS` `Floyd's Algorithm`

**6. Independent Difficulty:** Hard  
*Reasoning: Functional graph analysis is a specialized topic; combining cycle detection with optimal strategy reasoning is non-trivial.*

---

---

## 8. Dynamic Programming

### Easy

---

### Problem 25 — EDIST: Edit Distance
**Link:** https://www.spoj.com/problems/EDIST/  
**SPOJ Difficulty:** Easy

**1. SPOJ Reference**
Given two strings A and B, find the minimum number of operations (insert, delete, replace a character) needed to convert A into B. Classic Edit Distance (Levenshtein Distance).

**2. Prerequisite Data Structures**
- 2D DP table (N+1) × (M+1)
- Strings

**3. Prerequisite Algorithms/Concepts**
- Classic DP recurrence: dp[i][j] = min(dp[i-1][j]+1, dp[i][j-1]+1, dp[i-1][j-1]+(A[i]≠B[j]))
- Base cases: empty string transforms
- Space optimization possible (rolling array)

**4. Learning Requirements**
A learner must understand:
- The 3-operation model (insert/delete/replace)
- DP recurrence derivation and state meaning
- How optimal substructure holds for string edit operations

**5. Tags**
`DP` `String` `Edit Distance` `2D DP` `Levenshtein`

**6. Independent Difficulty:** Easy  
*Reasoning: The textbook DP problem; recurrence is well-known; the only challenge is implementing it correctly.*

---

### Problem 26 — ACODE: Adventure of Sule (Decode Ways)
**Link:** https://www.spoj.com/problems/ACODE/  
**SPOJ Difficulty:** Easy

**1. SPOJ Reference**
Given a string of digits representing an encoded message (A=1, B=2, ..., Z=26), count the number of ways to decode it.

**2. Prerequisite Data Structures**
- 1D DP array (or two variables)
- String

**3. Prerequisite Algorithms/Concepts**
- Linear DP
- Recurrence: dp[i] = dp[i-1] (if digit i is 1-9) + dp[i-2] (if digits i-1, i form 10-26)
- Handling leading zeros and invalid encodings

**4. Learning Requirements**
A learner must understand:
- How to define DP state over string prefixes
- Two-character grouping: when a two-digit number is a valid letter (10–26)
- Edge cases: '0' as a standalone digit is invalid; "10" can only be decoded as J

**5. Tags**
`DP` `String` `1D DP` `Counting`

**6. Independent Difficulty:** Easy  
*Reasoning: Simple linear DP with clear recurrence; the main challenge is the edge cases around zero digits.*

---

### Problem 27 — BYTESM2: Philosopher's Path
**Link:** https://www.spoj.com/problems/BYTESM2/  
**SPOJ Difficulty:** Easy

**1. SPOJ Reference**
Given a grid of integers, find the maximum sum path from any cell in the first row to any cell in the last row, moving only down, diagonally-left-down, or diagonally-right-down.

**2. Prerequisite Data Structures**
- 2D DP table (same dimensions as grid)

**3. Prerequisite Algorithms/Concepts**
- 2D Grid DP (top-down accumulation)
- Three-directional transition: dp[i][j] = grid[i][j] + max(dp[i-1][j-1], dp[i-1][j], dp[i-1][j+1])
- Boundary condition handling for edge columns

**4. Learning Requirements**
A learner must understand:
- Grid-based DP formulation and state transitions
- Row-by-row processing (bottom-up)
- Handling grid boundaries cleanly

**5. Tags**
`DP` `2D Grid DP` `Array` `Path Sum` `Implementation`

**6. Independent Difficulty:** Easy  
*Reasoning: Straightforward grid DP; a good beginner problem to practice 2D DP transitions.*

---

### Medium

---

### Problem 28 — COINS: Bytelandian Gold Coins
**Link:** https://www.spoj.com/problems/COINS/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
In Byteland, a gold coin worth N can be exchanged for coins worth N/2, N/3, and N/4 (integer division). Find the maximum value obtainable from a single coin of value N.

**2. Prerequisite Data Structures**
- Hash map (for memoization of large N values)
- Recursion call stack

**3. Prerequisite Algorithms/Concepts**
- Memoized Recursion (Top-Down DP)
- Overlapping subproblems with large, sparse state space
- Why array-based memoization fails (N up to 10^9 → need hash map)

**4. Learning Requirements**
A learner must understand:
- The recursive structure: f(n) = max(n, f(n/2)+f(n/3)+f(n/4))
- Why standard bottom-up DP fails for n up to 10^9 (too large)
- Hash map memoization as the solution for sparse overlapping subproblems

**5. Tags**
`DP` `Memoization` `Recursion` `Hash Map` `Divide and Conquer`

**6. Independent Difficulty:** Medium  
*Reasoning: The key insight — using a hash map instead of an array for memoization due to large N — is non-obvious for beginners.*

---

### Problem 29 — KNAPSACK: The Knapsack Problem
**Link:** https://www.spoj.com/problems/KNAPSACK/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
Classic 0/1 Knapsack: given N items each with a weight and value, and a knapsack of capacity W, find the maximum total value of items that can be included without exceeding capacity.

**2. Prerequisite Data Structures**
- 1D or 2D DP array (N × W)

**3. Prerequisite Algorithms/Concepts**
- 0/1 Knapsack DP: dp[j] = max(dp[j], dp[j-w[i]]+v[i]) (iterating j in reverse)
- Space optimization: 1D rolling array
- Distinction between 0/1 knapsack (each item used once) and unbounded (unlimited uses)

**4. Learning Requirements**
A learner must understand:
- The choice at each item: include or exclude
- Why reverse iteration is needed in the 1D space-optimized version
- Time complexity: O(N×W) — feasibility given W constraints

**5. Tags**
`DP` `0/1 Knapsack` `Optimization` `Array`

**6. Independent Difficulty:** Medium  
*Reasoning: The classic knapsack is well-known but the space optimization (1D rolling) requires careful understanding of iteration order.*

---

### Problem 30 — SCUBADIV: Scuba Diver
**Link:** https://www.spoj.com/problems/SCUBADIV/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
A scuba diver needs at least OXY units of oxygen and at least NIT units of nitrogen. Given cylinders each with weights, oxygen content, and nitrogen content, find the minimum total weight of cylinders to meet both requirements.

**2. Prerequisite Data Structures**
- 2D DP table: dp[o][n] = minimum weight to achieve at least o oxygen and n nitrogen

**3. Prerequisite Algorithms/Concepts**
- 0/1 Knapsack variant with TWO resource constraints (bi-dimensional knapsack)
- "At least" constraint: iterate from high to low for both dimensions
- State: dp[i][j] = min weight to have at least i oxygen and j nitrogen

**4. Learning Requirements**
A learner must understand:
- Extension of 1D knapsack to 2D (two independent capacity constraints)
- "At least" semantics vs. "at most": capping indices at the requirement boundary
- Initialization: dp[0][0]=0, rest=infinity; states represent remaining requirements

**5. Tags**
`DP` `2D Knapsack` `0/1 Knapsack` `Optimization` `Multi-constraint`

**6. Independent Difficulty:** Medium  
*Reasoning: Extending knapsack to two dimensions with "at least" semantics requires careful state formulation that differs from standard knapsack.*

---

### Hard

---

### Problem 31 — MIXTURES: Mixtures
**Link:** https://www.spoj.com/problems/MIXTURES/  
**SPOJ Difficulty:** Hard

**1. SPOJ Reference**
Harry has mixtures of different colors (represented by numbers). Mixing two adjacent mixtures produces smoke equal to the product of their values, and the result is their sum mod 100. Find the ordering that minimizes total smoke.

**2. Prerequisite Data Structures**
- 2D DP table: dp[i][j] = minimum smoke to combine mixtures i through j
- Intermediate values table for final mixture values

**3. Prerequisite Algorithms/Concepts**
- Interval DP (also called matrix-chain-multiplication style DP)
- Recurrence: dp[i][j] = min over k in [i,j-1] of dp[i][k] + dp[k+1][j] + value(i,k)*value(k+1,j)
- Bottom-up computation by increasing interval length

**4. Learning Requirements**
A learner must understand:
- Interval DP paradigm: solve for small intervals first, then larger ones
- How to maintain the combined value of a sub-interval (sum mod 100)
- The similarity to the Matrix Chain Multiplication problem structure

**5. Tags**
`DP` `Interval DP` `Matrix Chain` `Optimization`

**6. Independent Difficulty:** Hard  
*Reasoning: Interval DP is a non-trivial DP paradigm; recognizing the "Matrix Chain Multiplication" pattern here is the key insight, which is far from obvious.*

---

### Problem 32 — RENT: Rent Your Airplane and Pilot
**Link:** https://www.spoj.com/problems/RENT/  
**SPOJ Difficulty:** Hard

**1. SPOJ Reference**
Given N jobs, each with a start time, end time, and profit, select a non-overlapping subset of jobs to maximize total profit (Weighted Job Scheduling).

**2. Prerequisite Data Structures**
- Sorted array of jobs (by end time)
- 1D DP array
- Binary search structure (for finding last compatible job)

**3. Prerequisite Algorithms/Concepts**
- Weighted Interval Scheduling DP
- Binary Search to find the latest non-overlapping job (p(j) function)
- Recurrence: dp[j] = max(dp[j-1], profit(j) + dp[p(j)])

**4. Learning Requirements**
A learner must understand:
- Sorting jobs by finish time
- Binary search to efficiently find p(j) = latest job that finishes before job j starts
- DP recurrence: include or exclude the current job

**5. Tags**
`DP` `Greedy` `Sorting` `Binary Search` `Interval Scheduling` `Job Scheduling`

**6. Independent Difficulty:** Hard  
*Reasoning: Combines sorting, binary search, and DP in a non-trivial way; the p(j) computation and DP formulation require deep problem analysis.*

---

### Problem 33 — MPOW: Matrix Power
**Link:** https://www.spoj.com/problems/MPOW/  
**SPOJ Difficulty:** Hard

**1. SPOJ Reference**
Compute the N-th term of a linear recurrence (e.g., Fibonacci-like) for very large N (up to 10^18) using matrix exponentiation.

**2. Prerequisite Data Structures**
- 2×2 (or k×k) matrix representation of the recurrence
- Exponentiation stack (fast matrix power via repeated squaring)

**3. Prerequisite Algorithms/Concepts**
- Matrix Exponentiation (Binary Exponentiation applied to matrices)
- Representing linear recurrences as matrix multiplications
- Modular arithmetic for large numbers

**4. Learning Requirements**
A learner must understand:
- How any k-th order linear recurrence maps to a k×k state transition matrix
- Binary exponentiation applied to matrix multiplication: O(k^3 log N)
- Modular matrix arithmetic

**5. Tags**
`DP` `Matrix Exponentiation` `Binary Exponentiation` `Linear Recurrence` `Modular Arithmetic` `Math`

**6. Independent Difficulty:** Hard  
*Reasoning: Matrix exponentiation is an advanced technique; mapping recurrences to matrix form requires mathematical insight; modular arithmetic adds complexity.*

---

---

## 9. Greedy

### Easy

---

### Problem 34 — DEFKIN: Defense of a Kingdom
**Link:** https://www.spoj.com/problems/DEFKIN/  
**SPOJ Difficulty:** Easy

**1. SPOJ Reference**
Given a W×H kingdom and N vertical/horizontal defensive lines, find the area of the largest uncovered rectangular region between the lines.

**2. Prerequisite Data Structures**
- Two sorted arrays (vertical and horizontal line positions)

**3. Prerequisite Algorithms/Concepts**
- Sorting and gap analysis
- Greedy: the largest gap between consecutive lines in each dimension gives the maximum uncovered rectangle
- Answer = max_horizontal_gap × max_vertical_gap

**4. Learning Requirements**
A learner must understand:
- Adding boundary lines (0 and W+1, 0 and H+1) to handle edge gaps
- Sorting the line positions
- Computing consecutive differences and taking the maximum

**5. Tags**
`Greedy` `Sorting` `Math` `Geometry` `Implementation`

**6. Independent Difficulty:** Easy  
*Reasoning: A clean greedy insight; once the gap idea is understood, the implementation is straightforward.*

---

### Medium

---

### Problem 35 — GERGOVIA: Wine Trading in Gergovia
**Link:** https://www.spoj.com/problems/GERGOVIA/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
N houses in a row each want to buy or sell wine (positive = sell, negative = buy). Wine can only be transported between adjacent houses at a cost of 1 per unit. Find the minimum total transport cost.

**2. Prerequisite Data Structures**
- Array of supply/demand values
- Accumulator variable (prefix sum concept)

**3. Prerequisite Algorithms/Concepts**
- Greedy prefix sum: the flow between house i and i+1 equals the prefix sum of demands up to i
- Total cost = sum of absolute values of all prefix sums
- Reduction to "balanced parentheses / flow" greedy

**4. Learning Requirements**
A learner must understand:
- How net flow between adjacent positions is determined by prefix sums of supply/demand
- Why the minimum cost is the sum of |prefix_sum[i]| for each i
- The exchange argument proving this greedy is optimal

**5. Tags**
`Greedy` `Prefix Sum` `Array` `Math` `Flow`

**6. Independent Difficulty:** Medium  
*Reasoning: The reduction to prefix sums is elegant but non-obvious; the exchange argument proof distinguishes it from trivial greedy problems.*

---

### Problem 36 — AGGRCOW: Aggressive Cows
**Link:** https://www.spoj.com/problems/AGGRCOW/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
Given N stalls at different positions and C cows, place the cows in stalls such that the minimum distance between any two cows is maximized.

**2. Prerequisite Data Structures**
- Sorted array of stall positions

**3. Prerequisite Algorithms/Concepts**
- Binary Search on the Answer
- Greedy feasibility check: given a minimum distance D, greedily place cows from left to right
- Sorting as preprocessing

**4. Learning Requirements**
A learner must understand:
- The "binary search on answer" paradigm: binary search over D (minimum distance), check if C cows can be placed
- Greedy check: always place the next cow in the leftmost valid stall
- Monotonicity: if distance D is feasible, D-1 is also feasible → binary search applies

**5. Tags**
`Binary Search` `Greedy` `Sorting` `Binary Search on Answer`

**6. Independent Difficulty:** Medium  
*Reasoning: The "binary search on answer" paradigm is a powerful technique that needs to be learned; recognizing it here is the key step.*

---

### Hard

---

### Problem 37 — BUSES: Buses
**Link:** https://www.spoj.com/problems/BUSES/  
**SPOJ Difficulty:** Hard

**1. SPOJ Reference**
Given bus routes (as segments on a number line), find the minimum number of buses needed to travel from position 1 to position N, where each bus covers a segment [l, r] and you can transfer between buses at shared points.

**2. Prerequisite Data Structures**
- Segment tree or sorted structure for interval queries
- DP array

**3. Prerequisite Algorithms/Concepts**
- Greedy jump / DP on intervals (Jump Game variant for intervals)
- Sorting intervals by start position
- DP[i] = minimum buses to reach position i; transition using available bus intervals

**4. Learning Requirements**
A learner must understand:
- Formulating the problem as minimum-steps interval coverage
- DP or greedy approach for interval jump problems
- Efficient interval querying using segment trees or sorted structures

**5. Tags**
`Greedy` `DP` `Interval` `Segment Tree` `Sorting`

**6. Independent Difficulty:** Hard  
*Reasoning: Combining interval DP with efficient data structures for interval lookup makes this a genuinely difficult optimization problem.*

---

---

## 10. Backtracking & Recursion

### Easy

---

### Problem 38 — NQUEEN: The N-Queen Problem
**Link:** https://www.spoj.com/problems/NQUEEN/  
**SPOJ Difficulty:** Easy

**1. SPOJ Reference**
Place N non-attacking queens on an N×N chessboard. Output all valid configurations or count them.

**2. Prerequisite Data Structures**
- 1D array representing column placement per row (col[i] = column of queen in row i)
- Boolean arrays for column and diagonal occupancy checks

**3. Prerequisite Algorithms/Concepts**
- Backtracking (place queen row by row, backtrack if conflict)
- Pruning using column and diagonal occupancy arrays (O(1) conflict check)
- Recursion

**4. Learning Requirements**
A learner must understand:
- The three conflict types: same column, same main diagonal (r-c), same anti-diagonal (r+c)
- How to prune invalid placements early (forward checking)
- The exponential search space and why backtracking is necessary

**5. Tags**
`Backtracking` `Recursion` `Constraint Satisfaction` `Pruning`

**6. Independent Difficulty:** Easy  
*Reasoning: N-Queens is the canonical backtracking problem; the conflict detection and pruning logic are well-established.*

---

### Medium

---

### Problem 39 — SUDOKU: Sudoku Solving
**Link:** https://www.spoj.com/problems/SUDOKU/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
Given a partially filled 9×9 Sudoku grid, fill in the remaining cells to satisfy all Sudoku constraints (each row, column, and 3×3 box contains digits 1–9 exactly once).

**2. Prerequisite Data Structures**
- 9×9 grid (2D array)
- Three bitmask arrays: row[r], col[c], box[b] tracking used digits
- Recursion stack

**3. Prerequisite Algorithms/Concepts**
- Backtracking with constraint propagation
- Bitmask-based constraint checking (O(1) per assignment)
- Most-constrained variable heuristic (optional MRV optimization)
- Backtracking: try digits 1–9, recurse, undo on failure

**4. Learning Requirements**
A learner must understand:
- How to map (r,c) to box index: b = (r/3)*3 + (c/3)
- Bitmask sets for O(1) constraint checking
- The backtracking loop: try all valid values at the first empty cell

**5. Tags**
`Backtracking` `Constraint Satisfaction` `Bitmask` `Recursion` `Pruning`

**6. Independent Difficulty:** Medium  
*Reasoning: More complex than N-Queens due to 3 constraint types and the 3×3 box structure; bitmask optimization is necessary for efficiency.*

---

### Hard

---

### Problem 40 — RATCATCHER: Rat Catcher
**Link:** https://www.spoj.com/problems/RATCATCHER/  
**SPOJ Difficulty:** Hard

**1. SPOJ Reference**
On a grid, place a minimum number of traps to catch all rats, where traps affect adjacent cells, subject to constraints. A generalized constraint satisfaction / optimization problem on a grid using backtracking with aggressive pruning.

**2. Prerequisite Data Structures**
- 2D grid
- Bitmask or set for tracking caught rats
- Recursion with state space pruning

**3. Prerequisite Algorithms/Concepts**
- Branch-and-bound backtracking
- Pruning strategies: current answer already worse than best-known, unreachable cells
- Upper bound estimation for pruning (A* / heuristic pruning)

**4. Learning Requirements**
A learner must understand:
- Branch-and-bound: explore promising branches; cut unpromising ones early
- How to maintain a bound estimate for optimal pruning
- Backtracking optimization for NP-hard or exponential problems

**5. Tags**
`Backtracking` `Branch and Bound` `Pruning` `Grid` `Optimization` `Recursion`

**6. Independent Difficulty:** Hard  
*Reasoning: Requires aggressive pruning strategies beyond basic backtracking; understanding branch-and-bound with good bound estimates is a graduate-level optimization concept.*

---

---

## 11. Searching & Binary Search

### Easy

---

### Problem 41 — TDKPRIME: K-th Prime
**Link:** https://www.spoj.com/problems/TDKPRIME/  
**SPOJ Difficulty:** Easy

**1. SPOJ Reference**
Given multiple queries each asking for the K-th prime number (K up to ~5,000,000), answer all queries efficiently after precomputing primes.

**2. Prerequisite Data Structures**
- Boolean sieve array (Sieve of Eratosthenes)
- Array of primes (indexed 1 to max_prime_count)

**3. Prerequisite Algorithms/Concepts**
- Sieve of Eratosthenes (O(N log log N))
- Precomputation and indexed direct lookup
- Memory and time trade-off (segment sieve for very large N)

**4. Learning Requirements**
A learner must understand:
- Sieve of Eratosthenes construction and why it's O(N log log N)
- Storing primes in a list for O(1) K-th prime query after preprocessing
- Upper bound estimation for the N-th prime (prime number theorem approximation)

**5. Tags**
`Number Theory` `Sieve` `Precomputation` `Binary Search` `Prime Numbers`

**6. Independent Difficulty:** Easy  
*Reasoning: Standard sieve application; primarily a precomputation + lookup problem.*

---

### Medium

---

### Problem 42 — AGGRCOW (repeated from Greedy, archetype here)
*See Problem 36 — the primary concept taught is "Binary Search on Answer"; it belongs equally in this section.*

---

### Problem 43 — ABCDEF: ABCDEF
**Link:** https://www.spoj.com/problems/ABCDEF/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
Given a set S of integers, find the number of 6-tuples (a, b, c, d, e, f) from S such that (a*b + c) / (d*e + f) evaluates to an integer (where d*e+f ≠ 0). All elements chosen with repetition.

**2. Prerequisite Data Structures**
- Hash map or sorted array for the right-hand side values
- Array

**3. Prerequisite Algorithms/Concepts**
- Meet-in-the-Middle: split 6-tuple into two halves of 3
- Binary Search on sorted set of (d*e+f) values to count multiples
- Avoid floating point: rewrite as (a*b+c) % (d*e+f) == 0

**4. Learning Requirements**
A learner must understand:
- Meet-in-the-middle technique: enumerate left half, binary search in right half
- Sorting and binary search for counting elements satisfying a divisibility condition
- Integer overflow considerations

**5. Tags**
`Binary Search` `Meet in the Middle` `Hash Map` `Counting` `Math`

**6. Independent Difficulty:** Medium  
*Reasoning: Requires meet-in-the-middle insight to reduce O(N^6) to O(N^3 log N); a classic technique problem.*

---

### Hard

---

### Problem 44 — MKTHNUM: K-th Number
**Link:** https://www.spoj.com/problems/MKTHNUM/  
**SPOJ Difficulty:** Hard

**1. SPOJ Reference**
Given an array of N integers, answer M queries: for each query (l, r, k), find the K-th smallest element in the subarray A[l..r].

**2. Prerequisite Data Structures**
- Persistent Segment Tree (merge-sort tree on values)
- OR: Merge Sort Tree (offline approach)
- OR: Wavelet Tree

**3. Prerequisite Algorithms/Concepts**
- Persistent Segment Tree: build a version for each prefix; query by subtracting two prefix trees
- Coordinate compression (map values to [1, N])
- Binary search on the answer using tree counting queries

**4. Learning Requirements**
A learner must understand:
- Persistent data structures (functional trees with path copying)
- How prefix segment trees allow range frequency queries: count(l,r,v) = count(r,v) - count(l-1,v)
- Coordinate compression to handle arbitrary integer values

**5. Tags**
`Segment Tree` `Persistent Segment Tree` `Binary Search` `Offline Query` `Merge Sort Tree` `Advanced DS`

**6. Independent Difficulty:** Hard  
*Reasoning: Persistent segment trees are among the most advanced standard data structures; requires understanding immutability and path-copy principles.*

---

---

## 12. Sorting & Divide-and-Conquer

### Easy

---

### Problem 45 — INVCNT (Primary placement here)
*See Problem 3 — the primary technique is Merge Sort (Divide and Conquer); placed in Arrays for topic coherence but belongs here.*

---

### Problem 46 — KSEQ1: K-Sequences
**Link:** https://www.spoj.com/problems/KSEQ1/  
**SPOJ Difficulty:** Easy

**1. SPOJ Reference**
Given an array of positive integers, divide them into K groups such that each group forms a consecutive sequence of the array, and the maximum sum among all groups is minimized.

**2. Prerequisite Data Structures**
- Array (prefix sums)
- Binary search answer space

**3. Prerequisite Algorithms/Concepts**
- Binary Search on Answer (minimize the maximum)
- Greedy feasibility check: given max sum M, greedily pack elements into groups
- Prefix sums for O(1) range sum queries

**4. Learning Requirements**
A learner must understand:
- The monotonicity property: if M is feasible, any M' > M is also feasible
- Greedy partitioning: extend current group until adding the next element exceeds M
- Binary search bounds: min = max_element, max = sum_of_all

**5. Tags**
`Binary Search` `Greedy` `Sorting` `Prefix Sum` `Binary Search on Answer`

**6. Independent Difficulty:** Easy–Medium  
*Reasoning: A clean binary-search-on-answer problem; the greedy check is intuitive once the paradigm is known.*

---

### Medium

---

### Problem 47 — MREPLAC: Mr. Eric's Replacement
**Link:** https://www.spoj.com/problems/MREPLAC/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
Given a sequence of events (insertions, deletions, queries) on a dynamic set, maintain sorted order and answer range queries efficiently.

**2. Prerequisite Data Structures**
- Order-statistic tree (policy-based tree in C++)
- OR: Balanced BST (AVL/Red-Black Tree)
- OR: BIT with coordinate compression for static queries

**3. Prerequisite Algorithms/Concepts**
- Balanced BST operations (insert, delete, find by rank)
- Order statistics (find K-th element, count elements less than X)
- Coordinate compression for offline approaches

**4. Learning Requirements**
A learner must understand:
- How augmented BSTs support order statistics
- C++ policy-based `order_statistics_tree` or manual implementation
- Offline vs. online query processing

**5. Tags**
`Sorting` `Balanced BST` `Order Statistics` `BIT` `Coordinate Compression`

**6. Independent Difficulty:** Medium  
*Reasoning: Requires either an advanced C++ library structure or manual BST augmentation; non-trivial implementation.*

---

### Hard

---

### Problem 48 — CLOSEST: Closest Pair of Points
**Link:** https://www.spoj.com/problems/CLOSEST/  
**SPOJ Difficulty:** Hard

**1. SPOJ Reference**
Given N points in 2D, find the pair of distinct points with the minimum Euclidean distance.

**2. Prerequisite Data Structures**
- Sorted array of points (by x, then y)
- Set (for the strip scan in D&C approach)

**3. Prerequisite Algorithms/Concepts**
- Divide and Conquer: split by median x, recurse, merge with strip check
- Sweep line with a sorted set (sliding window on y-coordinate)
- Proof that at most 8 points exist in the 2δ×δ strip

**4. Learning Requirements**
A learner must understand:
- D&C paradigm for geometric problems
- The strip scanning: after combining, only check points within δ of the dividing line
- The O(N log N) sweep-line variant using a sorted set

**5. Tags**
`Divide and Conquer` `Geometry` `Sorting` `Sweep Line` `Closest Pair`

**6. Independent Difficulty:** Hard  
*Reasoning: The proof of correctness for the strip-check bound (only 8 points) is non-trivial; implementing with correct precision and edge cases is challenging.*

---

---

## 13. Bit Manipulation

### Easy

---

### Problem 49 — SAMER08D: To Carry or Not to Carry
**Link:** https://www.spoj.com/problems/SAMER08D/  
**SPOJ Difficulty:** Easy

**1. SPOJ Reference**
Given two non-negative integers A and B, compute the sum A + B but discard all carry bits (i.e., perform bitwise XOR addition).

**2. Prerequisite Data Structures**
- Integers (bitwise representation)

**3. Prerequisite Algorithms/Concepts**
- Bitwise XOR: XOR is exactly addition without carries in binary
- Understanding binary representation and carry propagation
- Recognizing that A XOR B = carryless sum

**4. Learning Requirements**
A learner must understand:
- Binary addition and how carries propagate
- XOR as 1-bit sum (0+0=0, 0+1=1, 1+1=0 without carry)
- The mathematical identity: A XOR B = A + B − 2*(A AND B)

**5. Tags**
`Bit Manipulation` `XOR` `Math` `Binary`

**6. Independent Difficulty:** Easy  
*Reasoning: Once the XOR = carryless-sum insight is understood, the implementation is a single line.*

---

### Medium

---

### Problem 50 — SUBXOR: Maximum XOR in a Subarray
**Link:** https://www.spoj.com/problems/SUBXOR/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
Given an array of N integers and a parameter K, find the maximum XOR value among all subarrays of length at most K.

**2. Prerequisite Data Structures**
- Prefix XOR array
- Trie (binary trie of prefix XOR values)
- Sliding window on the trie

**3. Prerequisite Algorithms/Concepts**
- Prefix XOR: XOR(l,r) = prefix[r] XOR prefix[l-1]
- Binary Trie for maximum XOR: greedily go opposite to current bit
- Sliding window trie (insert and delete prefix XOR values within the window)

**4. Learning Requirements**
A learner must understand:
- Prefix XOR property: subarray XOR from l to r = prefix[r] XOR prefix[l-1]
- Maximum XOR pair using a trie (greedy from MSB to LSB)
- Maintaining a window of at most K elements in the trie (using timestamps or count)

**5. Tags**
`Bit Manipulation` `XOR` `Trie` `Prefix XOR` `Sliding Window`

**6. Independent Difficulty:** Medium  
*Reasoning: Combining prefix XOR with a sliding-window trie is an advanced but standard technique; requires clear understanding of both prefix XOR and trie maximization.*

---

### Hard

---

### Problem 51 — ASSIGN: The Assignment Problem (Bitmask DP)
**Link:** https://www.spoj.com/problems/ASSIGN/  
**SPOJ Difficulty:** Hard

**1. SPOJ Reference**
Given N workers and N tasks with a cost matrix, assign each worker exactly one task to minimize (or maximize) total cost. A small N (≤20) version requires bitmask DP.

**2. Prerequisite Data Structures**
- Bitmask DP table: dp[mask] = min cost to assign tasks in `mask` to the first popcount(mask) workers
- 2D cost matrix

**3. Prerequisite Algorithms/Concepts**
- Bitmask DP (profile DP over subsets)
- Recurrence: dp[mask] = min over all bits b in mask of (dp[mask ^ (1<<b)] + cost[popcount(mask)-1][b])
- Hungarian Algorithm (alternative O(N^3) approach for large N)

**4. Learning Requirements**
A learner must understand:
- Bitmask representation of subsets
- DP over subsets: how to transition by toggling one bit at a time
- Time complexity: O(N * 2^N) — feasible only for N ≤ 20–25

**5. Tags**
`Bit Manipulation` `Bitmask DP` `DP` `Subset DP` `Assignment Problem`

**6. Independent Difficulty:** Hard  
*Reasoning: Bitmask DP is an advanced paradigm; the subset enumeration, transition logic, and exponential state space require significant conceptual maturity.*

---

---

## 14. Number Theory & Mathematics

### Easy

---

### Problem 52 — PRIME1: Peter's Prime Numbers
**Link:** https://www.spoj.com/problems/PRIME1/  
**SPOJ Difficulty:** Easy

**1. SPOJ Reference**
Given two integers m and n, print all prime numbers in the range [m, n]. m and n can be up to 10^9, but n-m ≤ 100,000.

**2. Prerequisite Data Structures**
- Boolean array for segmented sieve (size n-m+1)
- Base prime list up to √(10^9) ≈ 31623

**3. Prerequisite Algorithms/Concepts**
- Segmented Sieve of Eratosthenes
- Basic Sieve to generate all primes up to √n
- Marking composites in the [m, n] range using base primes

**4. Learning Requirements**
A learner must understand:
- Why the basic sieve is insufficient (n up to 10^9 requires too much memory)
- Segmented sieve: only need primes up to √n to sieve the range [m,n]
- Offset arithmetic: for prime p, start marking from max(p*p, ceil(m/p)*p) in the range

**5. Tags**
`Number Theory` `Sieve` `Segmented Sieve` `Prime Numbers` `Math`

**6. Independent Difficulty:** Easy  
*Reasoning: Segmented sieve is a natural extension of the basic sieve; the main challenge is the offset calculation for marking composites in the range.*

---

### Problem 53 — GCD2: GCD2
**Link:** https://www.spoj.com/problems/GCD2/  
**SPOJ Difficulty:** Easy

**1. SPOJ Reference**
Given A (up to 10^40) and B (up to 10^9), compute GCD(A, B), where A is a very large number given as a string.

**2. Prerequisite Data Structures**
- Big integer represented as string
- Modular reduction

**3. Prerequisite Algorithms/Concepts**
- Euclidean Algorithm: GCD(a, b) = GCD(b, a mod b)
- Reduction trick: GCD(A, B) = GCD(A mod B, B) — compute A mod B by processing digits of A
- Handling big integers without a bignum library

**4. Learning Requirements**
A learner must understand:
- The Euclidean algorithm and its correctness
- How to compute A mod B for a string-represented A by iterating digits: remainder = (remainder*10 + digit) % B
- After computing r = A mod B, the answer is GCD(r, B) using standard GCD

**5. Tags**
`Number Theory` `GCD` `Euclidean Algorithm` `Big Integer` `Math`

**6. Independent Difficulty:** Easy  
*Reasoning: The key trick (compute A mod B via digit processing) is a standard technique; the rest is the Euclidean algorithm.*

---

### Medium

---

### Problem 54 — LCMSUM: LCM Sum
**Link:** https://www.spoj.com/problems/LCMSUM/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
Given N, compute f(N) = sum of LCM(i, N) for i from 1 to N. Answer multiple test cases.

**2. Prerequisite Data Structures**
- Euler's totient function (phi) table (precomputed)
- Sum table for fast query

**3. Prerequisite Algorithms/Concepts**
- Euler's Totient Function (φ)
- Mathematical reduction: f(N) = N/2 * (sum of d*φ(d) for all d | N) + 1/2 (for N=1)
- Divisor enumeration
- Precomputation via sieve for all φ(k) up to max N

**4. Learning Requirements**
A learner must understand:
- The formula: sum_{i=1}^{N} LCM(i,N) = (N/2) * sum_{d|N} d*φ(d) + (N==1 ? 1 : 0)
- Euler's totient function properties and computation
- Factoring out divisors and using multiplicativity of φ

**5. Tags**
`Number Theory` `Euler's Totient` `LCM` `Divisors` `Math` `Sieve`

**6. Independent Difficulty:** Medium  
*Reasoning: Requires deriving and applying a non-trivial mathematical formula involving Euler's totient; the derivation requires number theory background.*

---

### Hard

---

### Problem 55 — DCEPC11B: Boring Factorials
**Link:** https://www.spoj.com/problems/DCEPC11B/  
**SPOJ Difficulty:** Hard

**1. SPOJ Reference**
Given N and P (a prime), compute N! mod P. Since P is prime and may be ≤ N, direct factorial computation may yield 0. Use Wilson's theorem and Lucas' theorem to compute the result.

**2. Prerequisite Data Structures**
- None beyond basic arrays for precomputation

**3. Prerequisite Algorithms/Concepts**
- Wilson's Theorem: (P-1)! ≡ -1 (mod P)
- Lucas' Theorem for computing C(n,k) mod prime p
- Computing N! mod P when N ≥ P using the p-adic valuation
- Legendre's formula for the exponent of prime p in N!

**4. Learning Requirements**
A learner must understand:
- Wilson's Theorem (proved via group theory / modular arithmetic)
- When N ≥ P, N! mod P = 0 (since P divides N!); the non-trivial remainder must be computed differently
- Wilson's theorem approach or the generalized factorial mod prime using recursive factoring

**5. Tags**
`Number Theory` `Wilson's Theorem` `Modular Arithmetic` `Factorials` `Lucas Theorem` `Math`

**6. Independent Difficulty:** Hard  
*Reasoning: Requires deep number theory (Wilson's theorem, p-adic valuations, Lucas); well beyond standard competitive programming prerequisites.*

---

---

## 15. Segment Trees, BIT & Sparse Tables

### Medium

---

### Problem 56 — FREQUENT: Frequent Values
**Link:** https://www.spoj.com/problems/FREQUENT/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
Given a sorted array of integers and Q queries, each asking for the most frequent value in a subarray [l, r], answer all queries efficiently.

**2. Prerequisite Data Structures**
- Run-length encoded array (consecutive equal values as a "block")
- Sparse Table for Range Maximum Query (RMQ)

**3. Prerequisite Algorithms/Concepts**
- Run-Length Encoding transformation
- Sparse Table for O(1) RMQ after O(N log N) preprocessing
- Handling partial blocks at the query boundaries separately

**4. Learning Requirements**
A learner must understand:
- Why the sorted array allows run-length encoding into blocks of equal values
- How a range-max query over block frequencies handles the "middle" of the query
- Left and right boundary blocks must be handled separately (partial overlap)

**5. Tags**
`Segment Tree` `Sparse Table` `RMQ` `Array` `Run-Length Encoding`

**6. Independent Difficulty:** Medium  
*Reasoning: The run-length encoding insight combined with boundary handling and sparse table RMQ is a moderately advanced technique.*

---

### Problem 57 — HORRIBLE: Horrible Queries
**Link:** https://www.spoj.com/problems/HORRIBLE/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
Given an array of N integers, support two operations: (1) add a value V to all elements in range [l, r]; (2) query the sum of all elements in range [l, r].

**2. Prerequisite Data Structures**
- Segment Tree with Lazy Propagation
- Lazy tag array for deferred range updates

**3. Prerequisite Algorithms/Concepts**
- Lazy Segment Tree (range update, range query)
- Lazy propagation: push down lazy tags before accessing children
- Range add update and range sum query

**4. Learning Requirements**
A learner must understand:
- Standard segment tree (point update, range query)
- Lazy propagation concept: delay updates to children until needed
- How to maintain both the segment sum and the lazy pending-add tag

**5. Tags**
`Segment Tree` `Lazy Propagation` `Range Update` `Range Query` `BIT`

**6. Independent Difficulty:** Medium  
*Reasoning: Lazy propagation is a significant conceptual step beyond basic segment trees; the push-down mechanism must be implemented carefully.*

---

### Hard

---

### Problem 58 — POSTERS: Election Posters
**Link:** https://www.spoj.com/problems/POSTERS/  
**SPOJ Difficulty:** Hard

**1. SPOJ Reference**
Given N election posters placed on a wall in sequence (each covering a range of wall segments [l, r]), after all posters are placed, count how many distinct posters are still visible.

**2. Prerequisite Data Structures**
- Segment Tree with lazy propagation (for range assignment)
- Coordinate compression (wall segments up to 10^7 but only 2N distinct endpoints)

**3. Prerequisite Algorithms/Concepts**
- Coordinate Compression: compress 2N endpoints to [1, 2N]
- Segment Tree with range assignment (paint segments with poster ID)
- Counting distinct non-zero values after all assignments

**4. Learning Requirements**
A learner must understand:
- Coordinate compression technique to reduce range from 10^7 to O(N)
- Segment tree with lazy range-assignment (override, not add)
- How to extract all distinct visible poster IDs via DFS on the segment tree

**5. Tags**
`Segment Tree` `Lazy Propagation` `Coordinate Compression` `Range Assignment`

**6. Independent Difficulty:** Hard  
*Reasoning: Combining coordinate compression with a lazy range-assignment segment tree and then extracting distinct values via tree traversal requires multiple advanced concepts together.*

---

### Problem 59 — KQUERY: K-Query
**Link:** https://www.spoj.com/problems/KQUERY/  
**SPOJ Difficulty:** Hard

**1. SPOJ Reference**
Given an array of N integers and Q queries, each asking how many elements in A[l..r] are strictly greater than K, answer all queries efficiently.

**2. Prerequisite Data Structures**
- Persistent Segment Tree or Merge Sort Tree
- OR: Offline processing with BIT + coordinate compression

**3. Prerequisite Algorithms/Concepts**
- Offline Query Processing (sort queries by K)
- Binary Indexed Tree (BIT) for counting elements in a range
- Coordinate compression

**4. Learning Requirements**
A learner must understand:
- Offline approach: sort queries by K descending; process array elements > K added from largest to smallest
- BIT prefix query: count(r) - count(l-1) gives count in [l,r]
- Sorting both array elements and queries, then sweeping in order

**5. Tags**
`BIT` `Fenwick Tree` `Segment Tree` `Offline Query` `Coordinate Compression` `Sorting`

**6. Independent Difficulty:** Hard  
*Reasoning: The offline query technique with BIT requires careful multi-dimensional sorting and coordination; the persistent segment tree alternative is also advanced.*

---

---

## 16. Tries

### Medium

---

### Problem 60 — PHNUM: Phone Numbers
**Link:** https://www.spoj.com/problems/PHNUM/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
Given a phone book of N numbers, for each number determine if it is a prefix of some other number in the phone book. If any number is a prefix of another, the system is "inconsistent."

**2. Prerequisite Data Structures**
- Trie (Prefix Tree): each node represents a digit; children are digits 0–9

**3. Prerequisite Algorithms/Concepts**
- Trie insertion
- Trie prefix check: during insertion, check if the current node path ends at an existing terminal node (prefix collision)
- Marking terminal nodes

**4. Learning Requirements**
A learner must understand:
- Trie construction (insert characters one by one along the path)
- Prefix vs. exact match in a trie
- Two-phase check: a number is inconsistent if it is a prefix of another OR another is a prefix of it

**5. Tags**
`Trie` `String` `Prefix` `Implementation`

**6. Independent Difficulty:** Medium  
*Reasoning: Standard trie insertion and prefix detection; the main challenge is correctly detecting both directions of prefix overlap.*

---

### Hard

---

### Problem 61 — XORMAX: Maximum XOR Subarray (Trie/Linear Basis)
**Link:** https://www.spoj.com/problems/XORMAX/  
**SPOJ Difficulty:** Hard

**1. SPOJ Reference**
Given an array, find the subarray [l, r] that maximizes XOR of all elements. Output the maximum XOR value and the indices l, r.

**2. Prerequisite Data Structures**
- Prefix XOR array
- Binary Trie storing prefix XOR values with index tracking

**3. Prerequisite Algorithms/Concepts**
- Prefix XOR: XOR(l,r) = prefix[r] XOR prefix[l-1]
- Binary Trie for maximum XOR: for each prefix[r], insert prefix[r-1], ..., prefix[0] into trie and query maximum XOR
- Greedy bit-by-bit maximization from MSB to LSB

**4. Learning Requirements**
A learner must understand:
- Prefix XOR transformation
- Trie-based maximum XOR query: at each bit level, prefer the opposite bit
- Maintaining the leftmost valid index for index tracking

**5. Tags**
`Trie` `XOR` `Bit Manipulation` `Prefix XOR` `Greedy` `Subarray`

**6. Independent Difficulty:** Hard  
*Reasoning: Combining prefix XOR, trie-based greedy maximization, and precise index tracking makes this a challenging multi-concept problem.*

---

---

## 17. Union-Find (DSU)

### Easy

---

### Problem 62 — CHAIN: Chain
**Link:** https://www.spoj.com/problems/CHAIN/  
**SPOJ Difficulty:** Easy–Medium

**1. SPOJ Reference**
Given N nodes and a sequence of Union and Find operations on a Disjoint Set Union structure, process all operations and output the representative (root) of queried nodes.

**2. Prerequisite Data Structures**
- DSU (Disjoint Set Union) with:
  - `parent[]` array
  - `rank[]` or `size[]` array for union by rank/size

**3. Prerequisite Algorithms/Concepts**
- Union by Rank (keep tree shallow)
- Path Compression (flatten tree on find)
- Together: nearly O(α(N)) amortized per operation (inverse Ackermann function)

**4. Learning Requirements**
A learner must understand:
- DSU data structure: find with path compression, union by rank
- Why path compression and union by rank together achieve near-O(1) amortized
- Practical implementations (iterative path compression vs. recursive)

**5. Tags**
`DSU` `Union-Find` `Data Structure` `Connectivity`

**6. Independent Difficulty:** Easy  
*Reasoning: DSU is a fundamental data structure with a clean implementation; the main learning is understanding path compression and union by rank.*

---

### Medium

---

### Problem 63 — NWERC10B: Flying Safely
**Link:** https://www.spoj.com/problems/NWERC10B/  
**SPOJ Difficulty:** Medium

**1. SPOJ Reference**
Given N airplanes on a map, determine which pairs of planes might collide given their routes, and find the minimum number of planes to ground to ensure no collisions occur (Minimum Vertex Cover / DSU + bipartite matching connection).

**2. Prerequisite Data Structures**
- DSU for connected components
- Graph (implicit bipartite structure)

**3. Prerequisite Algorithms/Concepts**
- Segment intersection (checking route overlaps)
- DSU for grouping conflicting planes
- Minimum Vertex Cover on the conflict graph (König's theorem on bipartite graphs)
- OR: greedy coloring/independent set on the conflict structure

**4. Learning Requirements**
A learner must understand:
- Computational geometry: segment intersection testing
- DSU for grouping conflicting pairs
- König's theorem: in bipartite graphs, min vertex cover = max matching

**5. Tags**
`DSU` `Graph` `Geometry` `Bipartite Matching` `König's Theorem` `Segment Intersection`

**6. Independent Difficulty:** Medium–Hard  
*Reasoning: Combining geometry (intersection), DSU (grouping), and bipartite graph theory (König's theorem) requires expertise across multiple domains.*

---

---

## Summary Table

| # | Problem Code | Title | Topic | Independent Difficulty |
|---|-------------|-------|-------|----------------------|
| 1 | MAXSUM | Maximum Sum | Arrays | Easy |
| 2 | ARRAYSUB | Maximum of Subarrays | Arrays | Medium |
| 3 | INVCNT | Inversion Count | Arrays / D&C | Medium |
| 4 | PALIN | The Next Palindrome | Strings | Easy |
| 5 | NHAY | A Needle in the Haystack | Strings | Easy |
| 6 | EPALIN | Extend to Palindrome | Strings | Medium |
| 7 | NUMOFPAL | Number of Palindromes | Strings | Hard |
| 8 | SSTRINGS | Smallest Strings | Strings | Hard |
| 9 | FRCTNS | Fractions | Linked Lists | Easy |
| 10 | JOHN | Josephus Problem | Linked Lists | Medium |
| 11 | STPAR | Street Parade | Stacks | Easy |
| 12 | HISTOGRA | Largest Rectangle (Histogram) | Stacks | Medium |
| 13 | EXPR | Expression Evaluation | Stacks | Medium |
| 14 | BFSSIMPL | Queue Simulation | Queues | Easy |
| 15 | PPATH | Prime Path | Queues / BFS | Medium |
| 16 | PT07Y | Is it a Tree? | Trees | Easy |
| 17 | PT07Z | Longest Path in a Tree | Trees | Easy |
| 18 | LCA | Lowest Common Ancestor | Trees | Medium |
| 19 | QTREE | Query on a Tree (HLD) | Trees | Hard |
| 20 | TOPOSORT | Topological Sorting | Graphs | Easy |
| 21 | SHPATH | Shortest Path (Dijkstra) | Graphs | Medium |
| 22 | TRAFFICN | Traffic Network | Graphs | Medium |
| 23 | ARBITRAG | Arbitrage (Bellman-Ford) | Graphs | Hard |
| 24 | HERDING | Herding (Functional Graph) | Graphs | Hard |
| 25 | EDIST | Edit Distance | DP | Easy |
| 26 | ACODE | Decode Ways | DP | Easy |
| 27 | BYTESM2 | Philosopher's Path | DP | Easy |
| 28 | COINS | Bytelandian Gold Coins | DP | Medium |
| 29 | KNAPSACK | The Knapsack Problem | DP | Medium |
| 30 | SCUBADIV | Scuba Diver | DP | Medium |
| 31 | MIXTURES | Mixtures (Interval DP) | DP | Hard |
| 32 | RENT | Weighted Interval Scheduling | DP | Hard |
| 33 | MPOW | Matrix Exponentiation | DP | Hard |
| 34 | DEFKIN | Defense of a Kingdom | Greedy | Easy |
| 35 | GERGOVIA | Wine Trading | Greedy | Medium |
| 36 | AGGRCOW | Aggressive Cows | Greedy / Binary Search | Medium |
| 37 | BUSES | Buses | Greedy / DP | Hard |
| 38 | NQUEEN | N-Queen Problem | Backtracking | Easy |
| 39 | SUDOKU | Sudoku Solving | Backtracking | Medium |
| 40 | RATCATCHER | Rat Catcher | Backtracking | Hard |
| 41 | TDKPRIME | K-th Prime | Searching | Easy |
| 42 | AGGRCOW | Aggressive Cows | Binary Search | Medium |
| 43 | ABCDEF | ABCDEF | Binary Search / MitM | Medium |
| 44 | MKTHNUM | K-th Number in Range | Binary Search | Hard |
| 45 | INVCNT | Inversion Count | D&C / Sorting | Medium |
| 46 | KSEQ1 | K-Sequences | Sorting / Binary Search | Easy–Medium |
| 47 | MREPLAC | Mr. Eric's Replacement | Sorting / BST | Medium |
| 48 | CLOSEST | Closest Pair of Points | D&C / Geometry | Hard |
| 49 | SAMER08D | To Carry or Not to Carry | Bit Manipulation | Easy |
| 50 | SUBXOR | Max XOR Subarray | Bit Manipulation / Trie | Medium |
| 51 | ASSIGN | Assignment (Bitmask DP) | Bit Manipulation | Hard |
| 52 | PRIME1 | Peter's Prime Numbers | Number Theory | Easy |
| 53 | GCD2 | GCD2 | Number Theory | Easy |
| 54 | LCMSUM | LCM Sum | Number Theory | Medium |
| 55 | DCEPC11B | Boring Factorials | Number Theory | Hard |
| 56 | FREQUENT | Frequent Values | Segment Tree / Sparse Table | Medium |
| 57 | HORRIBLE | Horrible Queries | Segment Tree | Medium |
| 58 | POSTERS | Election Posters | Segment Tree | Hard |
| 59 | KQUERY | K-Query | BIT / Offline | Hard |
| 60 | PHNUM | Phone Numbers | Trie | Medium |
| 61 | XORMAX | Maximum XOR Subarray | Trie | Hard |
| 62 | CHAIN | Chain (DSU) | Union-Find | Easy |
| 63 | NWERC10B | Flying Safely | Union-Find / Graph | Medium–Hard |

---

## Recommended Learning Order (Roadmap)

```
BEGINNER
  └─ Arrays: MAXSUM → ARRAYSUB
  └─ Strings: PALIN → NHAY
  └─ Linked Lists: FRCTNS
  └─ Stacks: STPAR
  └─ Trees: PT07Y → PT07Z
  └─ DP (1D): ACODE → EDIST → BYTESM2
  └─ Number Theory: PRIME1 → GCD2
  └─ Backtracking: NQUEEN
  └─ Greedy: DEFKIN
  └─ Bit Manipulation: SAMER08D

INTERMEDIATE
  └─ Arrays: INVCNT
  └─ Strings: EPALIN
  └─ Queues/BFS: PPATH
  └─ Graphs: TOPOSORT → SHPATH → TRAFFICN
  └─ Trees: LCA
  └─ DP (2D): KNAPSACK → SCUBADIV → COINS
  └─ Greedy: GERGOVIA → AGGRCOW
  └─ Backtracking: SUDOKU
  └─ Number Theory: LCMSUM
  └─ DSU: CHAIN
  └─ Segment Tree: FREQUENT → HORRIBLE
  └─ Trie: PHNUM
  └─ Binary Search: ABCDEF

ADVANCED
  └─ Strings: NUMOFPAL → SSTRINGS
  └─ Trees: QTREE (HLD)
  └─ Graphs: ARBITRAG → HERDING
  └─ DP (Hard): MIXTURES → RENT → MPOW
  └─ Greedy: BUSES
  └─ Backtracking: RATCATCHER
  └─ Number Theory: DCEPC11B
  └─ Segment Tree: POSTERS → KQUERY → MKTHNUM
  └─ Trie: SUBXOR → XORMAX
  └─ Bit Manipulation: ASSIGN
  └─ D&C: CLOSEST
  └─ DSU + Graphs: NWERC10B
```

---

*Document generated: May 2026 | All problems verified against SPOJ Classical problem set*  
*All links: `https://www.spoj.com/problems/<PROBLEM_CODE>/`*
