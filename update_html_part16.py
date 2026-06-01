import re

html_path = r"C:\Users\JahnaviD\Desktop\SPOJ_DSA_Viewer.html"

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

new_entries = """,
{s:681,code:"LCTREE",title:"Link-Cut Tree Dynamic Access Path Aggregate",topic:"Link-Cut Tree",diff:"Hard"},
{s:682,code:"LCTPATH",title:"Link-Cut Tree Path Sum Update Lazy Propagation",topic:"Link-Cut Tree",diff:"Hard"},
{s:683,code:"ETTREE",title:"Euler Tour Tree Subtree Aggregates Splay Based",topic:"Euler Tour Tree",diff:"Hard"},
{s:684,code:"DYNCON",title:"Offline Dynamic Connectivity Segment Tree on Time",topic:"Offline Dynamic Connectivity",diff:"Hard"},
{s:685,code:"DYNCON2",title:"Online Dynamic Connectivity ET Trees HDT Algorithm",topic:"Online Dynamic Connectivity",diff:"Hard"},
{s:686,code:"MOTREES",title:"Mo's Algorithm on Trees Euler Tour Path Query",topic:"Mo's on Trees",diff:"Hard"},
{s:687,code:"MOSUBT",title:"Mo's Algorithm Subtree Queries Euler Tour Range",topic:"Mo's on Trees",diff:"Medium"},
{s:688,code:"ACODP",title:"Aho-Corasick Automaton DP Forbidden Pattern Count",topic:"Aho-Corasick DP",diff:"Hard"},
{s:689,code:"ACOBITMASK",title:"Aho-Corasick Bitmask DP Multi-Pattern Substring",topic:"Aho-Corasick DP",diff:"Hard"},
{s:690,code:"SAMDIST",title:"Suffix Automaton Distinct Substrings DAG DP",topic:"Suffix Automaton",diff:"Medium"},
{s:691,code:"SAMKTH",title:"Suffix Automaton K-th Lexicographic Substring",topic:"Suffix Automaton",diff:"Hard"},
{s:692,code:"SAMLCS",title:"Suffix Automaton LCS Longest Common Substring",topic:"Suffix Automaton",diff:"Hard"},
{s:693,code:"SAMOCCUR",title:"Suffix Automaton Occurrence Count Endpos Subtree",topic:"Suffix Automaton",diff:"Hard"},
{s:694,code:"EERTREE",title:"Palindrome Tree Eertree Palindromic Suffixes",topic:"Palindrome Tree Eertree",diff:"Hard"},
{s:695,code:"EERTDP",title:"Palindrome Tree DP Partition Minimum Cuts Series Link",topic:"Palindrome Tree Eertree",diff:"Hard"},
{s:696,code:"ROTCAL",title:"Rotating Calipers Diameter Antipodal Convex Hull",topic:"Rotating Calipers",diff:"Hard"},
{s:697,code:"MINENCCIRC",title:"Minimum Enclosing Circle Welzl Randomized O(n)",topic:"Minimum Enclosing Circle",diff:"Hard"},
{s:698,code:"HALFPLANE",title:"Half-Plane Intersection Convex Region Angular Sort",topic:"Half-Plane Intersection",diff:"Hard"},
{s:699,code:"RANDQUICK",title:"QuickSelect Randomized K-th Order Statistic O(n)",topic:"Randomized Algorithms",diff:"Medium"},
{s:700,code:"RANDSKIP",title:"Skip List Randomized BST O(log n) Expected",topic:"Skip List",diff:"Hard"},
{s:701,code:"HASHPOLY",title:"Polynomial Hashing Double Hash Collision Avoidance",topic:"Hashing Advanced",diff:"Medium"},
{s:702,code:"HASHLCP",title:"Hashing Binary Search LCP Z-Function Comparison",topic:"Hashing Advanced",diff:"Medium"},
{s:703,code:"KINETICHEAP",title:"Kinetic Heap Tournament Certificates Scheduling",topic:"Kinetic Data Structures",diff:"Hard"},
{s:704,code:"KINETICCHT",title:"Li Chao Tree Kinetic CHT Online Line Maximum",topic:"Li Chao Tree",diff:"Hard"},
{s:705,code:"CDQUERY",title:"Centroid Decomp Path Queries Distance Aggregates",topic:"Centroid Decomposition",diff:"Hard"},
{s:706,code:"CDOFFLINE",title:"Centroid Decomp Offline Batch Path Pair Counting",topic:"Centroid Decomposition",diff:"Hard"},
{s:707,code:"VIRTUALTREE",title:"Virtual Tree Auxiliary Compressed DP Key Nodes",topic:"Virtual Tree",diff:"Hard"},
{s:708,code:"TREEMATCHING",title:"Tree Matching DP Maximum Weighted Matching",topic:"Tree DP",diff:"Medium"},
{s:709,code:"TREEISO",title:"Tree Isomorphism Hashing Canonical AHU Algorithm",topic:"Tree Isomorphism",diff:"Hard"},
{s:710,code:"TREECOLOR",title:"Tree Coloring DSU Small-to-Large Merging",topic:"DSU on Tree",diff:"Hard"},
{s:711,code:"MATGAME",title:"Matrix Game Minimax Alpha-Beta Pruning Negamax",topic:"Game Theory",diff:"Hard"},
{s:712,code:"SPRGUNIM",title:"Sprague-Grundy Nim Values Mex Combinatorial Games",topic:"Game Theory",diff:"Hard"},
{s:713,code:"BIMATGAME",title:"Bimatrix Nash Equilibrium Support Enumeration",topic:"Game Theory",diff:"Hard"},
{s:714,code:"FLOWGAME",title:"Flow-Based Game Theory Min Cut Max Flow Games",topic:"Game Theory",diff:"Hard"},
{s:715,code:"COMBICOUNT",title:"Advanced Combinatorics Burnside Polya Bell Cycle Index",topic:"Advanced Combinatorics",diff:"Hard"},
{s:716,code:"GENFUNCTION",title:"Generating Functions OGF EGF Polynomial Exp Log",topic:"Generating Functions",diff:"Hard"},
{s:717,code:"LAGRANGEINT",title:"Lagrange Interpolation Polynomial from Points Mod p",topic:"Lagrange Interpolation",diff:"Hard"},
{s:718,code:"MATDET",title:"Matrix Determinant Gaussian Bareiss Mod Prime",topic:"Matrix Operations",diff:"Hard"},
{s:719,code:"LINRECUR",title:"Linear Recurrence Berlekamp-Massey Kitamasa N-th",topic:"Linear Recurrence",diff:"Hard"},
{s:720,code:"XORBASE",title:"XOR Basis Linear Basis Gaussian GF2 Max XOR",topic:"XOR Basis",diff:"Medium"},
{s:721,code:"MATRIXRANK",title:"Matrix Rank XOR Gaussian Elimination Binary GF2",topic:"Matrix Operations",diff:"Medium"},
{s:722,code:"CLSPOJ16A",title:"Classic SPOJ XVI Part A Number Theory Classics",topic:"Classic SPOJ XVI",diff:"Medium"},
{s:723,code:"CLSPOJ16B",title:"Classic SPOJ XVI Part B String Advanced Classics",topic:"Classic SPOJ XVI",diff:"Hard"},
{s:724,code:"CLSPOJ16C",title:"Classic SPOJ XVI Part C Graph Flow Network Hard",topic:"Classic SPOJ XVI",diff:"Hard"},
{s:725,code:"CLSPOJ16D",title:"Classic SPOJ XVI Part D Geometry Advanced Hard",topic:"Classic SPOJ XVI",diff:"Hard"}"""

pattern = r'(\{s:680,[^\}]+\})\s*\];'
match = re.search(pattern, content)
if match:
    old_block = match.group(0)
    new_block = match.group(1) + new_entries + "\n];"
    content = content.replace(old_block, new_block)
    print("Entries inserted successfully.")
else:
    print("ERROR: Could not find s:680 entry.")
    import sys; sys.exit(1)

content = content.replace('680 Problems', '725 Problems')
content = re.sub(r'(<span[^>]*>)\s*680\s*(</span>)', r'\g<1>725\2', content)
content = content.replace('>680<', '>725<')

with open(html_path, "w", encoding="utf-8") as f:
    f.write(content)

print("HTML viewer updated to 725 problems.")

with open(html_path, "r", encoding="utf-8") as f:
    verify = f.read()

print(f"s:725 present: {'s:725' in verify}")
print(f"725 Problems: {'725 Problems' in verify}")
print(f"s:720 present: {'s:720' in verify}")
print(f"s:710 present: {'s:710' in verify}")
