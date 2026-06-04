import re

html_file = r"C:\Users\JahnaviD\Desktop\SPOJ_DSA_Viewer.html"

with open(html_file, "r", encoding="utf-8") as f:
    content = f.read()

new_entries = """,
    {s:771,code:"LCTACCESS",title:"Link-Cut Tree Access Splay Preferred Path Operations",topic:"Link-Cut Tree",diff:"Hard"},
    {s:772,code:"LCTPATH",title:"Link-Cut Tree Path Aggregate Update Query Dynamic Forest",topic:"Link-Cut Tree",diff:"Hard"},
    {s:773,code:"LCTKTH",title:"Link-Cut Tree K-th Node on Path Dynamic Tree O(log n)",topic:"Link-Cut Tree",diff:"Hard"},
    {s:774,code:"DSUSMALL",title:"DSU on Tree Small-to-Large Merging Subtree Aggregates",topic:"DSU on Tree Small-to-Large",diff:"Hard"},
    {s:775,code:"DFSDSUTREE",title:"DSU on Tree DFS Heavy Child Subtree Offline Queries",topic:"DSU on Tree (SACK)",diff:"Hard"},
    {s:776,code:"MOONTREE",title:"Mo's Algorithm on Trees Path Queries Euler Tour",topic:"Mo on Trees",diff:"Hard"},
    {s:777,code:"OFFLINEDYNC",title:"Offline Dynamic Connectivity Segment Tree on Time DSU Rollback",topic:"Offline Dynamic Connectivity",diff:"Hard"},
    {s:778,code:"PARALLBS",title:"Parallel Binary Search Multiple Queries Binary Search Simultaneous",topic:"Parallel Binary Search",diff:"Hard"},
    {s:779,code:"FRACCASE",title:"Fractional Cascading Multi-Level Binary Search O(log n + k)",topic:"Fractional Cascading",diff:"Hard"},
    {s:780,code:"MATROIDINT",title:"Matroid Intersection Two Matroids Max Common Independent Set",topic:"Matroid Intersection",diff:"Hard"},
    {s:781,code:"HALLTHM",title:"Hall's Theorem Perfect Matching Deficiency Bipartite Applications",topic:"Hall's Theorem",diff:"Hard"},
    {s:782,code:"HLPPSFLOW",title:"Highest-Label Push-Relabel Max Flow O(V^2 sqrt E) HLPPS",topic:"Network Flow Advanced",diff:"Hard"},
    {s:783,code:"MINCOSTSCAL",title:"Min Cost Flow Cost Scaling Algorithm O(V^3 log V) SPFA",topic:"Network Flow Advanced",diff:"Hard"},
    {s:784,code:"LICHAOBASIC",title:"Li Chao Tree Dynamic Convex Hull Trick Line Minimum Query",topic:"Li Chao Tree",diff:"Medium"},
    {s:785,code:"LICHAOSEG",title:"Li Chao Tree Segment Insertion Line Segments Not Full Lines",topic:"Li Chao Tree",diff:"Hard"},
    {s:786,code:"DIVCONQDP",title:"Divide and Conquer DP Optimization Monotone Split O(n log n)",topic:"Divide and Conquer DP",diff:"Hard"},
    {s:787,code:"KNUTHDP",title:"Knuth-Yao DP Optimization O(n^2) Matrix Chain Optimal BST",topic:"Knuth-Yao DP",diff:"Hard"},
    {s:788,code:"SMAWALG",title:"SMAWK Algorithm Totally Monotone Matrix Row Minima O(n)",topic:"SMAWK Algorithm",diff:"Hard"},
    {s:789,code:"ALIENSTRICK",title:"Aliens Trick Lambda Optimization Lagrangian Relaxation DP",topic:"Aliens Trick",diff:"Hard"},
    {s:790,code:"SOSSUB",title:"SOS DP Sum over Subsets Bitmask O(n 2^n) Zeta Transform",topic:"SOS DP",diff:"Medium"},
    {s:791,code:"BITMASKADV",title:"Advanced Bitmask DP Broken Profile Profile DP Grid Tiling",topic:"Broken Profile DP",diff:"Hard"},
    {s:792,code:"DIGITDPADV",title:"Digit DP Advanced Tight Constraint Multiple Conditions",topic:"Digit DP Advanced",diff:"Hard"},
    {s:793,code:"MATEXPODP",title:"Matrix Exponentiation Linear Recurrence DP O(k^3 log n)",topic:"Matrix Exponentiation DP",diff:"Hard"},
    {s:794,code:"BERLMASS",title:"Berlekamp-Massey Algorithm Minimal Linear Recurrence Recovery",topic:"Berlekamp-Massey",diff:"Hard"},
    {s:795,code:"SPRSETREE",title:"Sparse Table Static RMQ O(1) Query O(n log n) Preprocess",topic:"Sparse Table",diff:"Easy"},
    {s:796,code:"BLOCKSORT",title:"Block Sort Merge Sort Counting Inversions BIT Advanced",topic:"Inversion Count",diff:"Medium"},
    {s:797,code:"CDQDIVCON",title:"CDQ Divide and Conquer Offline 3D Partial Order",topic:"CDQ Divide and Conquer",diff:"Hard"},
    {s:798,code:"MOADVANCED",title:"Mo's Algorithm Advanced Modifications Rollback Offline",topic:"Mo's Advanced",diff:"Hard"},
    {s:799,code:"TREEHASH",title:"Tree Hashing Isomorphism Detection Canonical Labeling",topic:"Tree Hashing",diff:"Hard"},
    {s:800,code:"GRAPHHASH",title:"Graph Hashing Weisfeiler-Lehman Isomorphism Approximation",topic:"Graph Hashing",diff:"Hard"},
    {s:801,code:"RANDOMHASH",title:"Randomized Hashing Rolling Hash Collision Avoidance",topic:"Rolling Hash",diff:"Medium"},
    {s:802,code:"BLOSSOMM",title:"Blossom Algorithm General Graph Maximum Matching O(V^3)",topic:"Blossom Algorithm",diff:"Hard"},
    {s:803,code:"TUTTE",title:"Tutte Matrix Random Perfect Matching Detection O(n^3)",topic:"Tutte Matrix",diff:"Hard"},
    {s:804,code:"STRPERIOD",title:"String Periodicity Lemma Fine and Wilf Border Array KMP",topic:"String Periodicity",diff:"Medium"},
    {s:805,code:"MANACHERS2",title:"Manacher's Algorithm All Palindromic Substrings O(n)",topic:"Manacher's Algorithm",diff:"Medium"},
    {s:806,code:"ZTFUNCTION",title:"Z-Function Z-Array String Matching Pattern Occurrence O(n)",topic:"Z-Function",diff:"Easy"},
    {s:807,code:"SUFFAUTOM",title:"Suffix Automaton SAM All Substrings Count Distinct O(n)",topic:"Suffix Automaton",diff:"Hard"},
    {s:808,code:"SAMLCS",title:"SAM Longest Common Substring Multiple Strings Generalized",topic:"Suffix Automaton",diff:"Hard"},
    {s:809,code:"PALINDTREE",title:"Palindromic Tree Eertree All Distinct Palindromes O(n)",topic:"Palindromic Tree",diff:"Hard"},
    {s:810,code:"ACHOTREE",title:"Aho-Corasick Automaton Multi-Pattern Matching Failure Links",topic:"Aho-Corasick",diff:"Hard"},
    {s:811,code:"CLSPOJ18A",title:"Classic SPOJ XVIII Part A Segment Tree Merge Persistent",topic:"Classic SPOJ XVIII",diff:"Hard"},
    {s:812,code:"CLSPOJ18B",title:"Classic SPOJ XVIII Part B Advanced DP Techniques",topic:"Classic SPOJ XVIII",diff:"Hard"},
    {s:813,code:"CLSPOJ18C",title:"Classic SPOJ XVIII Part C Network Flow Applications",topic:"Classic SPOJ XVIII",diff:"Hard"},
    {s:814,code:"CLSPOJ18D",title:"Classic SPOJ XVIII Part D Computational Geometry Hard",topic:"Classic SPOJ XVIII",diff:"Hard"},
    {s:815,code:"CLSPOJ18E",title:"Classic SPOJ XVIII Part E Miscellaneous Masters Compilation",topic:"Classic SPOJ XVIII",diff:"Hard"}"""

# Find s:770 entry and insert after the closing of the PROBLEMS array
idx = content.rfind("{s:770,")
if idx == -1:
    print("ERROR: could not find s:770 entry")
    exit(1)

end_770 = content.find("}", idx)
end_770 = content.find("\n", end_770)
close_idx = content.find("];", end_770)
if close_idx == -1:
    print("ERROR: could not find closing ];")
    exit(1)

content = content[:close_idx] + new_entries + "\n  ];" + content[close_idx+2:]

# Update counts
content = content.replace("770 SPOJ DSA Problems", "815 SPOJ DSA Problems")
content = content.replace(">770 Problems<", ">815 Problems<")
content = re.sub(r'(<span[^>]*class="[^"]*stat-badge[^"]*"[^>]*>)\s*770\s*(<)', r'\g<1>815\2', content)

with open(html_file, "w", encoding="utf-8") as f:
    f.write(content)

print("SUCCESS: HTML viewer updated to 815 problems")
