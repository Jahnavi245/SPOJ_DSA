import re

html_path = r"C:\Users\JahnaviD\Desktop\SPOJ_DSA_Viewer.html"

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

new_entries = """,
{s:636,code:"MOUPDATE",title:"Mo's Algo with Updates Time Dimension",topic:"Mo's Algo with Updates",diff:"Hard"},
{s:637,code:"MSORTREE",title:"Merge Sort Tree Offline Range Count Less-Than",topic:"Merge Sort Tree",diff:"Hard"},
{s:638,code:"FRACCASC",title:"Fractional Cascading Cross-Level Pointers O(log n)",topic:"Fractional Cascading",diff:"Hard"},
{s:639,code:"VEBTREE",title:"Van Emde Boas Tree Integer Set O(log log U)",topic:"Van Emde Boas Tree",diff:"Hard"},
{s:640,code:"STBEATS",title:"Segment Tree Beats Ji Driver Range Chmin",topic:"Segment Tree Beats",diff:"Hard"},
{s:641,code:"SAIS",title:"SA-IS Suffix Array Induced Sorting O(n) Linear",topic:"SA-IS Suffix Array",diff:"Hard"},
{s:642,code:"LCMQUERY",title:"Offline LCM Range Queries Prime Factorization",topic:"Offline LCM Range Queries",diff:"Hard"},
{s:643,code:"GCDQUERY",title:"GCD Range Queries Sparse Table Idempotent",topic:"GCD Range Queries",diff:"Medium"},
{s:644,code:"PRIMEPI",title:"Prime Counting Lucy Hedgehog Meissel-Lehmer",topic:"Prime Counting Lucy Hedgehog",diff:"Hard"},
{s:645,code:"MINPRIME",title:"Min-25 Sieve Multiplicative Function Sum",topic:"Min-25 Sieve",diff:"Hard"},
{s:646,code:"VORONOI",title:"Voronoi Diagram Fortune Sweep Line Algorithm",topic:"Voronoi Diagram",diff:"Hard"},
{s:647,code:"DELAUNAY",title:"Delaunay Triangulation Randomized Incremental Flip",topic:"Delaunay Triangulation",diff:"Hard"},
{s:648,code:"FUNCGRAPH",title:"Functional Graph Cycles Rho Length Floyd Brent",topic:"Functional Graph Cycles",diff:"Medium"},
{s:649,code:"FUNCKTH",title:"Functional Graph K-th Node Binary Lifting",topic:"Functional Graph K-th",diff:"Medium"},
{s:650,code:"SPRTABLE",title:"Disjoint Sparse Table O(1) Non-Idempotent Range",topic:"Disjoint Sparse Table",diff:"Medium"},
{s:651,code:"BLOCKTREE",title:"Block Tree Compressed O(n sqrt n) Path Queries",topic:"Block Tree",diff:"Hard"},
{s:652,code:"MONOSTACK",title:"Monotone Stack Advanced Subarray Sum Contribution",topic:"Monotone Stack Advanced",diff:"Medium"},
{s:653,code:"CARTESIAN",title:"Cartesian Tree Treap RMQ In-Order Binary Tree",topic:"Cartesian Tree",diff:"Medium"},
{s:654,code:"OFFRANGE",title:"Offline Range Updates Difference Array Point Queries",topic:"Offline Range Updates",diff:"Easy"},
{s:655,code:"SCANLINE",title:"Sweep Line Area Union Rectangles Segment Tree",topic:"Sweep Line Area Union",diff:"Hard"},
{s:656,code:"SCANPERIM",title:"Sweep Line Perimeter Union Rectangles Segment Tree",topic:"Sweep Line Perimeter",diff:"Hard"},
{s:657,code:"PTCLOUD",title:"Closest Pair Divide Conquer Randomized O(n log n)",topic:"Closest Pair of Points",diff:"Hard"},
{s:658,code:"KDINTERSECT",title:"K-D Tree Range Search Nearest Neighbor 2D",topic:"K-D Tree",diff:"Hard"},
{s:659,code:"FASTEXP",title:"Fast Exponentiation Matrix Power Chain Optimization",topic:"Matrix Exponentiation Advanced",diff:"Medium"},
{s:660,code:"CHINESEREM",title:"CRT Garner Algorithm Mixed Radix Large Moduli",topic:"Chinese Remainder Theorem",diff:"Hard"},
{s:661,code:"DISCRETELOG",title:"Discrete Log Baby-Step Giant-Step Pohlig-Hellman",topic:"Discrete Logarithm",diff:"Hard"},
{s:662,code:"FACTORLARGE",title:"Integer Factorization Pollard Rho Miller-Rabin",topic:"Pollard Rho Factorization",diff:"Hard"},
{s:663,code:"PRIMROOT",title:"Primitive Root Modular Order Discrete Log Generator",topic:"Primitive Root",diff:"Hard"},
{s:664,code:"JACOBI",title:"Jacobi Legendre Symbol Tonelli-Shanks Quad Residue",topic:"Jacobi Symbol",diff:"Hard"},
{s:665,code:"GRAPHCOLOR",title:"Graph Coloring Greedy Backtrack Chromatic Polynomial",topic:"Graph Coloring",diff:"Hard"},
{s:666,code:"INDEPSET",title:"Maximum Independent Set Bitmask DP Complement Clique",topic:"Maximum Independent Set",diff:"Hard"},
{s:667,code:"EXACTCOVER",title:"Exact Cover Dancing Links Algorithm X DLX Sudoku",topic:"Dancing Links DLX",diff:"Hard"},
{s:668,code:"TREEWIDTH",title:"Tree Decomposition Width Elimination Order DP",topic:"Tree Decomposition",diff:"Hard"},
{s:669,code:"EXPANDER",title:"Expander Graphs Spectral Gap Random Walk Mixing",topic:"Expander Graphs",diff:"Hard"},
{s:670,code:"FLOWMIN",title:"Min Cost Max Flow SPFA Successive Shortest Path",topic:"Min Cost Max Flow",diff:"Hard"},
{s:671,code:"ASSIGN",title:"Assignment Problem Hungarian Algorithm Min Weight",topic:"Hungarian Algorithm",diff:"Hard"},
{s:672,code:"FLOWDMND",title:"Flow with Lower Bounds Circulation Feasibility",topic:"Flow with Lower Bounds",diff:"Hard"},
{s:673,code:"PROJECTSEL",title:"Project Selection Min Cut Source Sink Profit Loss",topic:"Project Selection Min Cut",diff:"Hard"},
{s:674,code:"STEINER2",title:"Steiner Tree General Graph DP Bitmask Terminals",topic:"Steiner Tree DP",diff:"Hard"},
{s:675,code:"GRAPHPART",title:"Graph Partitioning Planar Separator Spectral",topic:"Graph Partitioning",diff:"Hard"},
{s:676,code:"MINEDGECOVER",title:"Min Edge Cover Bipartite Matching Gallai Theorem",topic:"Min Edge Cover",diff:"Medium"},
{s:677,code:"WEIGHTMATCH",title:"Max Weight Matching General Graph Blossom Algorithm",topic:"Blossom Algorithm Weighted",diff:"Hard"},
{s:678,code:"CLSPOJ14A",title:"Classic SPOJ XV Part A Josephus Nim Gale-Shapley",topic:"Classic SPOJ XV",diff:"Medium"},
{s:679,code:"CLSPOJ14B",title:"Classic SPOJ XV Part B Burnside LGV Permanent",topic:"Classic SPOJ XV",diff:"Hard"},
{s:680,code:"CLSPOJ14C",title:"Classic SPOJ XV Part C Tree Graph Hard Classics",topic:"Classic SPOJ XV",diff:"Hard"}"""

# Replace last entry marker
old_tail = """{s:635,"""
# Find the last entry and closing ];
pattern = r'(\{s:635,[^\}]+\})\s*\];'
match = re.search(pattern, content)
if match:
    old_block = match.group(0)
    new_block = match.group(1) + new_entries + "\n];"
    content = content.replace(old_block, new_block)
    print("Entries inserted successfully.")
else:
    print("ERROR: Could not find s:635 entry. Pattern not matched.")
    import sys; sys.exit(1)

# Update title
content = re.sub(r'SPOJ DSA Problem Set \xe2\x80\x94 635 Problems', 
                 'SPOJ DSA Problem Set \u2014 680 Problems', content)
content = re.sub(r'SPOJ DSA Problem Set &mdash; 635 Problems',
                 'SPOJ DSA Problem Set &mdash; 680 Problems', content)
content = re.sub(r'SPOJ DSA Problem Set — 635 Problems',
                 'SPOJ DSA Problem Set — 680 Problems', content)

# Update stat badge (the number 635 in a span)
content = re.sub(r'(<span[^>]*>)\s*635\s*(</span>)', r'\g<1>680\2', content)

# Also update any plain 635 Problems text
content = content.replace('635 Problems', '680 Problems')
content = content.replace('>635<', '>680<')

with open(html_path, "w", encoding="utf-8") as f:
    f.write(content)

print("HTML viewer updated to 680 problems.")

# Verify
with open(html_path, "r", encoding="utf-8") as f:
    verify = f.read()

checks = [
    's:680' in verify,
    '680 Problems' in verify or '680</span>' in verify,
    's:679' in verify,
    's:678' in verify,
]
print(f"Verify s:680 present: {checks[0]}")
print(f"Verify 680 count: {checks[1]}")
print(f"Verify s:679: {checks[2]}")
print(f"Verify s:678: {checks[3]}")
