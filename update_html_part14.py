c = open('SPOJ_DSA_Viewer.html', encoding='utf-8').read()

new_entries = r"""s:590, code:"TREESUM",  title:"Tree Sum Queries Euler Tour BIT Subtree Path",        topic:"Tree Sum BIT LCA",               diff:"Medium"},
{s:591, code:"LCAOFF",   title:"Offline LCA Tarjan Union-Find Ancestor Query",              topic:"Offline LCA Tarjan",             diff:"Medium"},
{s:592, code:"LCABATCH", title:"LCA Batch Queries Binary Lifting Sparse Table",             topic:"LCA Binary Lifting",             diff:"Medium"},
{s:593, code:"DYNCONN",  title:"Link-Cut Tree Dynamic Tree Connectivity Access Splay",      topic:"Link-Cut Trees",                 diff:"Hard"},
{s:594, code:"LCTPATH",  title:"Link-Cut Tree Path Aggregate Lazy Root Change",             topic:"Link-Cut Trees",                 diff:"Hard"},
{s:595, code:"CDISTQ",   title:"Centroid Decomp Distance Queries All Pairs Path",           topic:"Centroid Decomp Distance",       diff:"Hard"},
{s:596, code:"CDCOUNT",  title:"Centroid Decomp Count Paths with Sum Constraint",           topic:"Centroid Decomp Counting",       diff:"Hard"},
{s:597, code:"WAVELET",  title:"Wavelet Tree K-th Smallest Range Frequency",                topic:"Wavelet Tree",                   diff:"Hard"},
{s:598, code:"PERTRIE",  title:"Persistent Trie XOR Queries Versioned Insertion",           topic:"Persistent Trie",                diff:"Hard"},
{s:599, code:"VIRTTREE", title:"Virtual Tree Auxiliary Subset Nodes DFS Order",             topic:"Virtual Tree",                   diff:"Hard"},
{s:600, code:"TSAT2",    title:"2-SAT Implication Graph SCC Satisfiability",               topic:"2-SAT",                          diff:"Hard"},
{s:601, code:"SAT2OPT",  title:"2-SAT Optimization Minimize True Variable Count",          topic:"2-SAT Optimization",             diff:"Hard"},
{s:602, code:"DOMTREE",  title:"Dominator Tree Lengauer-Tarjan DFS Semi-Dominator",        topic:"Dominator Tree",                 diff:"Hard"},
{s:603, code:"PBSEARCH", title:"Parallel Binary Search Offline Multiple BS Rounds",        topic:"Parallel Binary Search",         diff:"Hard"},
{s:604, code:"ALIENWC",  title:"Alien Trick Lambda Optimization WQS Binary Search DP",     topic:"Alien Trick WQS Binary Search",  diff:"Hard"},
{s:605, code:"MOSTREE",  title:"Mo's Algorithm on Trees Euler Tour DFS Flatten",           topic:"Mo's on Trees",                  diff:"Hard"},
{s:606, code:"DSUUNDO",  title:"DSU Rollback Offline Dynamic Connectivity Seg Time",       topic:"DSU Rollback Offline Connectivity",diff:"Hard"},
{s:607, code:"STRTOUR",  title:"Suffix Tree Ukkonen O(n) Online Suffix Links",              topic:"Suffix Tree Ukkonen",            diff:"Hard"},
{s:608, code:"STRQRY",   title:"Suffix Tree LRS LCS Distinct Substrings Queries",          topic:"Suffix Tree Applications",       diff:"Hard"},
{s:609, code:"PERSIST2", title:"Persistent Seg Tree Range K-th Smallest Version",          topic:"Persistent Seg Tree K-th",       diff:"Hard"},
{s:610, code:"SEGMERGE", title:"Segment Tree Merging Small-to-Large on Trees",             topic:"Segment Tree Merging",           diff:"Hard"},
{s:611, code:"SLOPETK",  title:"Slope Trick DP Convex Function Heap Breakpoints",          topic:"Slope Trick",                    diff:"Hard"},
{s:612, code:"CHTDIV",   title:"Convex Hull Trick Li Chao Tree Divide Conquer DP",         topic:"CHT Li Chao Tree",               diff:"Hard"},
{s:613, code:"KNAPBIG",  title:"Knapsack Large Meet in Middle Bitset DP",                  topic:"Meet in Middle Knapsack",        diff:"Hard"},
{s:614, code:"SUBARRAY", title:"Subarray Max Score Kadane XOR Trie Binary Search",         topic:"Subarray Variants",              diff:"Medium"},
{s:615, code:"PRIMESUM", title:"Prime Sum Goldbach Sieve Decomposition Verify",            topic:"Goldbach Primes",                diff:"Easy"},
{s:616, code:"PERMRANK", title:"Permutation Rank Factoriadic BIT Count Smaller",           topic:"Permutation Rank",               diff:"Medium"},
{s:617, code:"INVPERM",  title:"Inverse Permutation K-th Decode Factoriadic BIT",          topic:"K-th Permutation",               diff:"Medium"},
{s:618, code:"POLYREC",  title:"Polynomial Recurrence Berlekamp-Massey LFSR Minimal",      topic:"Berlekamp-Massey",               diff:"Hard"},
{s:619, code:"LINREC",   title:"Linear Recurrence Nth Term Kitamasa Matrix Exp",           topic:"Linear Recurrence Kitamasa",     diff:"Hard"},
{s:620, code:"EULERPHI", title:"Euler Totient Phi Sieve Multiplicative Properties",         topic:"Euler Totient Function",         diff:"Medium"},
{s:621, code:"MOBIUS",   title:"Mobius Function Inclusion-Exclusion Squarefree Sieve",     topic:"Mobius Function",                diff:"Hard"},
{s:622, code:"MOBIUSINV",title:"Mobius Inversion GCD Sum Dirichlet Totient",               topic:"Mobius Inversion GCD Sum",       diff:"Hard"},
{s:623, code:"COUNTMOD", title:"Count Integers mod m Digit DP CRT Remainder",              topic:"Digit DP Modular Count",         diff:"Hard"},
{s:624, code:"MATMUL",   title:"Matrix Multiplication Strassen O(n^2.81) Recursive",       topic:"Strassen Matrix Multiply",       diff:"Hard"},
{s:625, code:"BITMASK2", title:"Bitmask DP Sum over Subsets SOS Zeta Transform",           topic:"SOS DP",                         diff:"Hard"},
{s:626, code:"COVERING", title:"Set Cover Bitmask DP Minimum Sets Universe",               topic:"Set Cover DP",                   diff:"Hard"},
{s:627, code:"TSPBITMASK",title:"TSP Bitmask DP Held-Karp O(2^n n^2)",                    topic:"TSP Held-Karp",                  diff:"Hard"},
{s:628, code:"PCOVER",   title:"Profile DP Broken Profile Tiling Polyomino Grid",          topic:"Profile DP Tiling",              diff:"Hard"},
{s:629, code:"HAMILBITMASK",title:"Hamiltonian Path Bitmask DP Count All Paths",           topic:"Hamiltonian Path DP",            diff:"Hard"},
{s:630, code:"RECTMATCH", title:"Rectangle Matching 2D Pattern Grid FFT Hash",            topic:"2D Pattern Matching",            diff:"Medium"},
{s:631, code:"ARRTRANS", title:"Array Transformation Min Operations BFS Inversion",        topic:"Array Transformation",           diff:"Medium"},
{s:632, code:"COMPGAME", title:"Game Theory Sprague-Grundy Nim Composite Games",           topic:"Sprague-Grundy Theory",          diff:"Hard"},
{s:633, code:"IMPARTIAL",title:"Green Hackenbush Nim on Graphs Colon Principle",           topic:"Green Hackenbush",               diff:"Hard"},
{s:634, code:"NIMBIG",   title:"Nim Variants Staircase Wythoff Fibonacci Beatty",          topic:"Nim Variants",                   diff:"Hard"},
{s:635, code:"CLSSPOJ",  title:"Classic SPOJ XIV Interval DP Matrix Chain Egg Drop",       topic:"Classic SPOJ XIV",               diff:"Medium"}
];"""

old = 's:590, code:"TREESUM",  title:"Tree Sum Queries Euler Tour BIT Subtree Path",        topic:"Tree Sum BIT LCA",               diff:"Medium"}\n];'
print('found old:', old in c)
c2 = c.replace(old, new_entries)
c2 = c2.replace('SPOJ DSA Problem Set \u2014 590 Problems', 'SPOJ DSA Problem Set \u2014 635 Problems')
c2 = c2.replace('>590<', '>635<')
print('changed:', c != c2)
open('SPOJ_DSA_Viewer.html', 'w', encoding='utf-8').write(c2)
print('done')
