import re

html_file = r"C:\Users\JahnaviD\Desktop\SPOJ_DSA_Viewer.html"

with open(html_file, "r", encoding="utf-8") as f:
    content = f.read()

new_entries = """,
    {s:726,code:"WAVKTH",title:"Wavelet Tree K-th Smallest Range Quantile O(log V)",topic:"Wavelet Tree Advanced",diff:"Hard"},
    {s:727,code:"WAVUPD",title:"Persistent Wavelet Tree Range Updates Point Version",topic:"Wavelet Tree Advanced",diff:"Hard"},
    {s:728,code:"PERSISTROLLBACK",title:"Persistent Segment Tree Rollback Time Travel Queries",topic:"Persistent Segment Tree Rollback",diff:"Hard"},
    {s:729,code:"SQRTLAZY",title:"Sqrt Decomposition Lazy Blocks Range Update Range Query",topic:"Sqrt Decomp Advanced",diff:"Medium"},
    {s:730,code:"SQRTMERGE",title:"Sqrt Decomposition Block Rebuild Sorted Blocks Order Statistics",topic:"Sqrt Decomp Advanced",diff:"Hard"},
    {s:731,code:"HLDSUBTREE",title:"HLD Subtree + Path Queries Segment Tree Combined",topic:"HLD Subtree Queries",diff:"Hard"},
    {s:732,code:"OFFTREEQ",title:"Offline Tree Queries DFS Order BIT Euler Tour",topic:"Offline Tree Queries",diff:"Hard"},
    {s:733,code:"KRUSKALTREE",title:"Kruskal Reconstruction Tree Max Edge Weight LCA",topic:"Kruskal Reconstruction Tree",diff:"Hard"},
    {s:734,code:"STEINERTREE",title:"Steiner Tree on Tree Subset of Terminals Minimum Subtree",topic:"Steiner on Tree",diff:"Hard"},
    {s:735,code:"DOMTREE",title:"Dominator Tree Lengauer-Tarjan Algorithm O(n alpha n)",topic:"Dominator Tree",diff:"Hard"},
    {s:736,code:"2SATADVANCED",title:"2-SAT Advanced Forced Literals Implications Count Solutions",topic:"2-SAT Advanced",diff:"Hard"},
    {s:737,code:"MAXCLIQUE",title:"Maximum Clique Bron-Kerbosch Pruning Coloring Bound",topic:"Maximum Clique",diff:"Hard"},
    {s:738,code:"MAXINDSET2",title:"Maximum Independent Set Branch and Bound Mirror Count",topic:"Maximum Independent Set",diff:"Hard"},
    {s:739,code:"RANDCOLOR",title:"Randomized Graph Coloring Simulated Annealing Local Search",topic:"Randomized Algorithms",diff:"Hard"},
    {s:740,code:"FFTSTRING",title:"FFT String Matching Convolution Wildcard Pattern",topic:"FFT Variants",diff:"Hard"},
    {s:741,code:"FFTCOUNT",title:"FFT Counting Pairs Sum Equal Target Bitset Convolution",topic:"FFT Variants",diff:"Hard"},
    {s:742,code:"NTTMULTIMOD",title:"NTT Multi-Modulus Garner Large Coefficient Polynomial Multiply",topic:"NTT Multi-mod",diff:"Hard"},
    {s:743,code:"POLYSQRT",title:"Polynomial Square Root Inverse Logarithm Newton Iteration",topic:"Polynomial Newton",diff:"Hard"},
    {s:744,code:"POLYDIV",title:"Polynomial Division Modulo Quotient Remainder O(n log n)",topic:"Polynomial Newton",diff:"Hard"},
    {s:745,code:"MULTIEVAL",title:"Multi-Point Polynomial Evaluation Subproduct Tree O(n log2 n)",topic:"Polynomial Newton",diff:"Hard"},
    {s:746,code:"SEGTREENODE",title:"Segment Tree Nodes Beats Merge Complex Aggregate",topic:"Segment Tree Advanced",diff:"Hard"},
    {s:747,code:"BITADVANCED",title:"BIT Advanced 2D BIT Range Update Range Query Higher Dimension",topic:"BIT Advanced",diff:"Hard"},
    {s:748,code:"TREECENTROID",title:"Tree Centroid Finding DSU Balanced Partition Properties",topic:"Tree Centroid",diff:"Medium"},
    {s:749,code:"LCASTARSUM",title:"LCA Sum of Distances Star Query Tree Path Aggregates",topic:"LCA Advanced",diff:"Hard"},
    {s:750,code:"REROOTING",title:"Rerooting Technique Tree DP All Roots O(n)",topic:"Rerooting DP",diff:"Hard"},
    {s:751,code:"TREEFLAT",title:"Tree Flattening HLD DFS Order All Applications Combined",topic:"Tree Flattening",diff:"Hard"},
    {s:752,code:"OFFLINELCA",title:"Offline LCA Tarjan's O(n alpha) Union-Find DFS",topic:"Offline LCA",diff:"Medium"},
    {s:753,code:"ONLINELCA",title:"Online LCA Binary Lifting Sparse Table Euler Tour RMQ",topic:"Online LCA",diff:"Medium"},
    {s:754,code:"TREEDIAM2",title:"Tree Diameter Two BFS DFS Farthest Node Dynamic Updates",topic:"Tree Diameter",diff:"Medium"},
    {s:755,code:"GRAPHCYCLE",title:"All Cycles Enumeration Fundamental Cycle Basis DFS",topic:"Cycle Enumeration",diff:"Hard"},
    {s:756,code:"PLANARTEST",title:"Planarity Testing Boyer-Myrvold Left-Right Planarity",topic:"Planarity Testing",diff:"Hard"},
    {s:757,code:"PLANARDUAL",title:"Planar Graph Dual Max Flow Shortest Path Duality",topic:"Planar Graph Dual",diff:"Hard"},
    {s:758,code:"TSPSMALL",title:"TSP Bitmask DP Held-Karp O(2^n n^2) Hamiltonian Cycle",topic:"TSP Held-Karp",diff:"Hard"},
    {s:759,code:"HAMILPATH",title:"Hamiltonian Path Bitmask DP Directed Graph O(2^n n^2)",topic:"Hamiltonian Path",diff:"Hard"},
    {s:760,code:"KCYCLECOV",title:"K-Cycle Cover Perfect Matching Min Weight Graph Cover",topic:"K-Cycle Cover",diff:"Hard"},
    {s:761,code:"APPROXTSP",title:"TSP Approximation Christofides Algorithm 3/2 Ratio",topic:"TSP Approximation",diff:"Hard"},
    {s:762,code:"COMPRESION",title:"Coordinate Compression Offline Range Queries 2D 3D",topic:"Coordinate Compression",diff:"Medium"},
    {s:763,code:"DOMSET",title:"Minimum Dominating Set Tree DP Greedy Approximation",topic:"Dominating Set",diff:"Hard"},
    {s:764,code:"VERTEXCOVER",title:"Vertex Cover Tree DP König Bipartite Approx General",topic:"Vertex Cover",diff:"Hard"},
    {s:765,code:"CLSPOJ17A",title:"Classic SPOJ XVII Part A Data Structure Mastery",topic:"Classic SPOJ XVII",diff:"Hard"},
    {s:766,code:"CLSPOJ17B",title:"Classic SPOJ XVII Part B Graph Algorithm Hard",topic:"Classic SPOJ XVII",diff:"Hard"},
    {s:767,code:"CLSPOJ17C",title:"Classic SPOJ XVII Part C String DP Tree Combined",topic:"Classic SPOJ XVII",diff:"Hard"},
    {s:768,code:"CLSPOJ17D",title:"Classic SPOJ XVII Part D Number Theory Advanced",topic:"Classic SPOJ XVII",diff:"Hard"},
    {s:769,code:"CLSPOJ17E",title:"Classic SPOJ XVII Part E Geometry Medium Hard Mix",topic:"Classic SPOJ XVII",diff:"Hard"},
    {s:770,code:"CLSPOJ17F",title:"Classic SPOJ XVII Part F Interactive Problems Randomized",topic:"Classic SPOJ XVII",diff:"Hard"}"""

# Insert new entries before the closing ];
old_tail = r"    {s:725,"
idx = content.rfind("{s:725,")
if idx == -1:
    print("ERROR: could not find s:725 entry")
    exit(1)

# Find the end of the s:725 entry (next },\n or },\n    ]);
end_725 = content.find("}", idx)
end_725 = content.find("\n", end_725)

# Find the ];\n that closes the PROBLEMS array after s:725
close_idx = content.find("];", end_725)
if close_idx == -1:
    print("ERROR: could not find closing ];")
    exit(1)

# Insert new entries between end of s:725 line and ];
content = content[:close_idx] + new_entries + "\n  ];" + content[close_idx+2:]

# Update total count in title
content = content.replace("725 SPOJ DSA Problems", "770 SPOJ DSA Problems")
content = content.replace(">725 Problems<", ">770 Problems<")
content = content.replace("'725 Problems'", "'770 Problems'")
content = content.replace('"725 Problems"', '"770 Problems"')

# Update stat badge showing total count
import re
content = re.sub(r'(<span[^>]*class="[^"]*stat-badge[^"]*"[^>]*>)\s*725\s*(<)', r'\g<1>770\2', content)
content = re.sub(r'total["\s]*:["\s]*725', 'total: 770', content)
content = re.sub(r'PROBLEMS\.length.*?725', '', content)  # no-op if not present

# Also fix any plain "725" that represents the count in visible text badges
content = re.sub(r'(\bproblems?-count\b.*?)725', lambda m: m.group(0).replace('725','770'), content, flags=re.IGNORECASE)

with open(html_file, "w", encoding="utf-8") as f:
    f.write(content)

print("SUCCESS: HTML viewer updated to 770 problems")
