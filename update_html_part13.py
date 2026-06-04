c = open('SPOJ_DSA_Viewer.html', encoding='utf-8').read()

new_entries = r"""s:545, code:"PERMUT2",   title:"Derangement Forbidden Permutation Inclusion-Excl",  topic:"More Classic SPOJ XII",         diff:"Medium"},
{s:546, code:"SQTREE",   title:"Sqrt Decomp on Tree Path Block",                    topic:"Sqrt Decomp on Trees",           diff:"Hard"},
{s:547, code:"SQTREEU",  title:"Sqrt Tree Updates Block Rebuild",                   topic:"Sqrt Decomp on Trees",           diff:"Hard"},
{s:548, code:"DSUSMALL", title:"Small-to-Large Merging DSU Multiset Subtree",       topic:"Small-to-Large Merging",         diff:"Medium"},
{s:549, code:"DSUTREE",  title:"DSU on Tree Sack Offline Subtree Queries",          topic:"DSU on Tree",                    diff:"Hard"},
{s:550, code:"KINHEAP",  title:"Kinetic Heaps Priority Queue Moving Values",        topic:"Kinetic Data Structures",        diff:"Hard"},
{s:551, code:"TREAPBST", title:"Implicit Treap Split Merge Sequence Operations",    topic:"Implicit Treap",                 diff:"Hard"},
{s:552, code:"SPLAYTREE",title:"Splay Tree Self-Adjusting BST Split Merge",         topic:"Splay Tree",                     diff:"Hard"},
{s:553, code:"CHDIV",    title:"Convex Hull 3D Randomized Incremental",             topic:"3D Convex Hull",                 diff:"Hard"},
{s:554, code:"HPLANE",   title:"Half-Plane Intersection Feasible Region 2D LP",    topic:"Half-Plane Intersection",        diff:"Hard"},
{s:555, code:"MINKSUM",  title:"Minkowski Sum Two Convex Polygons Merge Edges",     topic:"Minkowski Sum",                  diff:"Hard"},
{s:556, code:"ROTCAL",   title:"Rotating Calipers Diameter Antipodal Pair Hull",    topic:"Rotating Calipers",              diff:"Hard"},
{s:557, code:"GSUFFIX",  title:"Generalized Suffix Array Multi-String LCP",         topic:"Generalized Suffix Array",       diff:"Hard"},
{s:558, code:"AHOCOMP",  title:"Aho-Corasick DP Automaton Matrix Exponentiation",   topic:"Aho-Corasick DP",                diff:"Hard"},
{s:559, code:"DICTCOMP", title:"Dictionary Compression LZ77 Suffix Array Match",    topic:"Dictionary Compression",         diff:"Hard"},
{s:560, code:"COUNTSTR", title:"Count Strings Suffix Automaton SAM Counting",       topic:"Suffix Automaton",               diff:"Hard"},
{s:561, code:"EXPTREE",  title:"Expression Tree Recursive Descent Parsing",         topic:"Expression Tree",                diff:"Medium"},
{s:562, code:"DQUERY2",  title:"D-Query II Online Distinct Range Persistent",       topic:"Persistent Seg Tree Online",     diff:"Hard"},
{s:563, code:"HLDXOR",   title:"HLD XOR Path Queries Segment Tree Range XOR",       topic:"HLD XOR",                        diff:"Hard"},
{s:564, code:"TREEISO",  title:"Tree Isomorphism AHU Canonical Hash Center",        topic:"Tree Isomorphism",               diff:"Hard"},
{s:565, code:"DIGROOT",  title:"Digital Root Digit Sum Congruence mod 9",            topic:"Digital Root",                   diff:"Easy"},
{s:566, code:"FLOW007",  title:"Max Flow Dinic BFS Level Graph Blocking Flow",       topic:"Maximum Flow",                   diff:"Medium"},
{s:567, code:"MMATCH",   title:"Max Bipartite Matching Hopcroft-Karp O(E sqrtV)",    topic:"Bipartite Matching",             diff:"Medium"},
{s:568, code:"STPATH",   title:"Shortest Path Bellman-Ford SPFA Negative Weights",   topic:"Bellman-Ford SPFA",              diff:"Medium"},
{s:569, code:"TRIOMINO", title:"Triomino Tiling L-Shaped Divide and Conquer",        topic:"Triomino Tiling",                diff:"Medium"},
{s:570, code:"ARITH",    title:"Arithmetic Expression Evaluation Large Numbers",     topic:"Expression Evaluation",          diff:"Medium"},
{s:571, code:"NTTMOD",   title:"NTT Polynomial Multiply mod Prime NTT-Friendly",     topic:"Number Theoretic Transform",     diff:"Hard"},
{s:572, code:"POLYPRD",  title:"Polynomial Multiplication FFT NTT Large Coeff",      topic:"Polynomial Multiply FFT NTT",    diff:"Hard"},
{s:573, code:"POLYINV",  title:"Polynomial Inverse mod x^n Newton Iteration",        topic:"Polynomial Inverse",             diff:"Hard"},
{s:574, code:"LOGPOLY",  title:"Formal Power Series Log Exp Derivative NTT",         topic:"Formal Power Series",            diff:"Hard"},
{s:575, code:"MATDET",   title:"Matrix Determinant Gaussian Elimination mod p",       topic:"Matrix Determinant",             diff:"Hard"},
{s:576, code:"MATRANK",  title:"Matrix Rank GF2 Gaussian Elimination Bitset",         topic:"Matrix Rank GF2",                diff:"Hard"},
{s:577, code:"CHEFEXQ",  title:"Range XOR Update Query Lazy Sqrt Decomp",             topic:"Range XOR Operations",           diff:"Medium"},
{s:578, code:"LUCIFER",  title:"Lucas Theorem Binomial Coefficient mod Prime",        topic:"Lucas Theorem",                  diff:"Medium"},
{s:579, code:"POLYTREE", title:"Labeled Tree Count Prufer Sequence Cayley",           topic:"Prufer Sequence Cayley",         diff:"Medium"},
{s:580, code:"TWOFL",    title:"Two-Commodity Flow Planar Duality Dual Shortest",     topic:"Two-Commodity Flow Planar",      diff:"Hard"},
{s:581, code:"BALLFALL", title:"Falling Ball Simulation Segment Events Query",        topic:"Falling Ball Simulation",        diff:"Medium"},
{s:582, code:"CBISQ",    title:"Count Bit Indexed Squares Digit DP Range",            topic:"Digit DP",                       diff:"Medium"},
{s:583, code:"MINMOVE",  title:"Min Moves Sorting Inversion Cycle Decomposition",     topic:"Permutation Moves",              diff:"Medium"},
{s:584, code:"ROOTED",   title:"Rerooted Tree Subtree Sum Euler Tour LCA",            topic:"Virtual Rerooting",              diff:"Hard"},
{s:585, code:"NUMGRAPH", title:"Number Spanning Trees Kirchhoff Matrix Tree",          topic:"Kirchhoff Matrix Tree",          diff:"Hard"},
{s:586, code:"TCOUNT",   title:"Triangle Count Edge Orientation Bitset A3",           topic:"Triangle Counting",              diff:"Hard"},
{s:587, code:"BIPART",   title:"Bipartiteness 2-Coloring BFS Odd Cycle Detection",    topic:"Bipartite Check",                diff:"Easy"},
{s:588, code:"CRECT",    title:"Count Rectangles Grid Bitset Row Pair AND",           topic:"Rectangle Counting",             diff:"Medium"},
{s:589, code:"NFACTOR",  title:"Number of Divisors Multiplicative Sieve SPF",         topic:"Divisor Count Sieve",            diff:"Easy"},
{s:590, code:"TREESUM",  title:"Tree Sum Queries Euler Tour BIT Subtree Path",        topic:"Tree Sum BIT LCA",               diff:"Medium"}
];"""

old = 's:545, code:"PERMUT2",   title:"Derangement Forbidden Permutation Inclusion-Excl",  topic:"More Classic SPOJ XII",         diff:"Medium"}\n];'
print('found old:', old in c)
c2 = c.replace(old, new_entries)
# Also update title and badge count
c2 = c2.replace('SPOJ DSA Problem Set \u2014 545 Problems', 'SPOJ DSA Problem Set \u2014 590 Problems')
c2 = c2.replace('>545<', '>590<')
print('changed:', c != c2)
open('SPOJ_DSA_Viewer.html', 'w', encoding='utf-8').write(c2)
print('done')
