# Mathematical Derivations and Structural Proofs — Trees and Graphs

**Concept ID:** `computer-science.data-structures.trees-graphs` | **Version:** `0.1.0`

---

## 1. Edge Count of a Tree ($|E| = |V| - 1$)

**Theorem 1.** Every finite tree $T = (V, E)$ with $n = |V| \ge 1$ vertices has exactly $n - 1$ edges.

*Proof (Induction on $n$):* Base case $n = 1$ has $0 = 1 - 1$ edges. For $n \ge 2$, any finite acyclic connected graph possesses at least one leaf $u$ of degree 1 (otherwise an edge-simple walk must revisit a vertex, forming a cycle). Deleting $u$ and its single incident edge produces a connected acyclic tree $T'$ on $n - 1$ vertices, which has $n - 2$ edges by hypothesis; restoring $u$ and its edge gives $|E(T)| = n - 1$. $\blacksquare$

---

## 2. Height Bounds of an $n$-Node Binary Tree

At depth $d \in \{0, \dots, h\}$, a binary tree of height $h$ contains at least 1 node and at most $2^d$ nodes. Summing over depths $0 \dots h$ gives $h + 1 \le n \le \sum_{d=0}^{h} 2^d = 2^{h+1} - 1 < 2^{h+1}$, yielding $\lfloor \log_2 n \rfloor \le h \le n - 1$. $\blacksquare$

---

## 3. Correctness of BST Inorder Traversal

**Theorem 3.** `inorder(T)` on a valid strict BST $T$ returns all keys in strictly ascending order.

*Proof (Structural Induction on $n$):* Empty tree ($n = 0$) returns `[]`. For $n \ge 1$ with root key $k$ and subtrees $L, R$ of size $< n$, strong induction guarantees `inorder(L)` and `inorder(R)` return sorted keys of $L$ and $R$. The global BST invariant ensures $\max(L) < k < \min(R)$, so `inorder(L) + [k] + inorder(R)` is strictly ascending and contains all keys of $T$. $\blacksquare$

---

## 4. Complexity of Adjacency-List BFS and Unweighted Shortest-Path Invariant

In `GraphAdjacencyList.bfs(s)`, each reachable vertex enters `visited` and the queue at most once ($\Theta(|V|)$ queue ops), and its adjacency list of size $\deg(v)$ is scanned once. By the Handshaking Lemma, total edge scans are at most $2|E|$ (undirected) or $|E|$ (directed), yielding $\Theta(|V| + |E|)$ total time. By induction on layer distance $d = 0, 1, 2, \dots$, every vertex at unweighted shortest-path distance $\delta(s, v) = d$ is discovered while expanding layer $d - 1$ before any distance-$d+1$ vertex is expanded, ensuring `distances[v] == delta(s, v)` (`cormen2022introduction`, Sec. 20.2).

---

## 5. Linear Time ($\Theta(n)$) of Bottom-Up Floyd Heap Construction

In `BinaryMinHeap(items)` with $n$ nodes and height $h = \lfloor \log_2 n \rfloor$, at most $\lceil n / 2^{j+1} \rceil$ nodes sit at height $j$ above the leaves, each requiring $O(j)$ sift-down work (`cormen2022introduction`, Sec. 6.3). Using $\sum_{j=0}^{\infty} j x^j = \frac{x}{(1-x)^2}$ at $x = 1/2$ yields $\sum_{j=0}^{\infty} j/2^j = 2$, so:

$$T_{\text{build}}(n) \le \sum_{j=0}^{h} \left\lceil \frac{n}{2^{j+1}} \right\rceil O(j) = O\left(n \sum_{j=0}^{\infty} \frac{j}{2^j}\right) = O(n)$$

Inspecting every non-leaf element requires $\Omega(n)$ work, giving tight $\Theta(n)$ time. $\blacksquare$
