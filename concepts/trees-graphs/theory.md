# Trees and Graphs

**Concept ID:** `computer-science.data-structures.trees-graphs`  
**Version:** `0.1.0` | **Validation Level:** `L0` (Preliminary Draft) | **Prerequisite:** `computer-science.data-structures.linear`

---

## 1. Graphs: Vertices, Edges, Types, and Representations

A **graph** $G = (V, E)$ models pairwise relations via a finite vertex set $V$ and edge set $E$ (`cormen2022introduction`, Ch. 20; `lehman2015mathcs`). In an **undirected graph**, edges are unordered pairs $\{u, v\}$ obeying the **Handshaking Lemma** $\sum_{v \in V} \deg(v) = 2|E|$; in a **directed graph (digraph)**, edges are ordered pairs $(u, v)$ with $\sum \deg^+(v) = \sum \deg^-(v) = |E|$. Graphs may be **weighted** ($w: E \to \mathbb{R}$) or **unweighted** ($w = 1$). A **path** connects successive adjacent vertices; a **cycle** begins and ends at the same vertex; and **connected components** partition an undirected graph into maximal mutually reachable vertex subsets.

| Metric | Adjacency List | Adjacency Matrix |
| :--- | :---: | :---: |
| Space Complexity | $\Theta(|V| + |E|)$ | $\Theta(|V|^2)$ |
| Check Edge $(u, v)$ | $O(\deg(u))$ (or $O(1)$ with hash map) | $\Theta(1)$ |
| Iterate Neighbors of $u$ | $\Theta(\deg(u))$ | $\Theta(|V|)$ |
| Full BFS / DFS Traversal | $\Theta(|V| + |E|)$ | $\Theta(|V|^2)$ |
| Primary Regime | Sparse graphs ($|E| \ll |V|^2$) | Dense graphs or constant-time edge queries |

---

## 2. Graph Traversals: BFS and DFS

On our benign fictional Campus Station Network ($V = \{\text{A,B,C,D,E,F}\}$, undirected edges `A-B, A-C, B-D, B-E, C-F, E-F`, neighbors explored lexicographically): **Breadth-First Search (BFS)** uses a FIFO Queue (`cormen2022introduction`, Sec. 20.2; `black2020dads`, `breadthfirst`) to visit vertices by increasing edge distance from `A` (`['A', 'B', 'C', 'D', 'E', 'F']`, distances `{A:0, B:1, C:1, D:2, E:2, F:2}`), guaranteeing shortest unweighted paths. **Depth-First Search (DFS)** uses recursion or an explicit LIFO Stack (`cormen2022introduction`, Sec. 20.3; `black2020dads`, `depthfirst`) to explore deeply before backtracking (`['A', 'B', 'D', 'E', 'F', 'C']`). Three-color DFS detects cycles in directed graphs, whereas parent-tracking DFS detects cycles in undirected graphs. Both BFS and DFS run in $\Theta(|V| + |E|)$ on adjacency lists.

---

## 3. Trees, Binary Trees, Binary Search Trees, and Balance

A **tree** is a connected, acyclic undirected graph satisfying $|E| = |V| - 1$ for $n \ge 1$ (`lehman2015mathcs`). Choosing a **root** defines parent, child, leaf, **depth** (edges from root; root = 0), and **height** (maximum node depth; empty tree = -1, single-node tree = 0).

A **general binary tree** allows at most two ordered children (`left`, `right`) with no value ordering, whereas a **Binary Search Tree (BST)** enforces the **global structural invariant** that *every* key in `x.left` is strictly less than `x.key` and *every* key in `x.right` is strictly greater than `x.key` (`cormen2022introduction`, Ch. 12; `black2020dads`, `binarySearchTree`). Height satisfies $\lfloor \log_2 n \rfloor \le h \le n - 1$: inserting `[4, 2, 6, 1, 3, 5, 7]` yields a balanced BST of height 2 ($O(\log n)$ queries), whereas inserting sorted keys `[1, 2, 3, 4, 5, 6, 7]` degrades an unbalanced BST into a linear chain of height 6 ($\Theta(n)$ queries). Depth-first traversals visit every node in $\Theta(n)$ time and $O(h)$ stack space: on the balanced 7-node BST, **preorder** gives `[4, 2, 1, 3, 6, 5, 7]`, **inorder** gives sorted `[1, 2, 3, 4, 5, 6, 7]`, and **postorder** gives `[1, 3, 2, 5, 7, 6, 4]`.

---

## 4. Introduction to Binary Heaps

A **binary min-heap** is a complete binary tree stored compactly in a zero-based array satisfying $\text{heap}[k] \le \text{heap}[2k+1]$ and $\text{heap}[k] \le \text{heap}[2k+2]$ with parent $\lfloor (k-1)/2 \rfloor$ (`cormen2022introduction`, Ch. 6; `python3docs_heapq`; `black2020dads`, `heap`). Completeness fixes height at $\lfloor \log_2 n \rfloor$ without explicit child pointers: `peek` runs in $\Theta(1)$, `push` and `pop` run in $O(\log n)$, and Floyd's bottom-up `build-heap` runs in **$\Theta(n)$ linear time** (`python3docs_heapq`). Unlike a BST, a heap orders only parent–child pairs, so searching an arbitrary key costs $\Theta(n)$.

---

## 5. Common Misconceptions, Assumptions, and Limitations

1. **"Checking `left.key < node.key < right.key` locally validates a BST."** False: a grandchild can violate an ancestor's bound; validation must propagate strict `(low, high)` intervals down the tree.
2. **"BFS computes shortest paths on weighted graphs."** False: BFS minimizes unweighted edge counts only; non-uniform positive weights require algorithms such as Dijkstra's.
3. **"Building a binary heap from an array takes $\Theta(n \log n)$."** False: top-down repeated insertion is $O(n \log n)$, but bottom-up sift-down construction is strictly $\Theta(n)$.

**Assumptions & Limitations:** Educational implementations cap sizes (`MAX_VERTICES = 1,000`, `MAX_TREE_NODES = 10,000`), use deterministic sorted neighbor order, and defer BST node deletion, self-balancing rotations (AVL/Red-Black), strongly connected components, and weighted shortest paths to intermediate packages.
