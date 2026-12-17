"""
AZWORXSCIENCE Mission 07 — Concept 05: Trees and Graphs
Concept ID: computer-science.data-structures.trees-graphs
Version: 0.1.0 | License: NOASSERTION

Educational, deterministic Python 3 implementations of GraphAdjacencyList
(directed/undirected, weighted/unweighted, adjacency matrix conversion, BFS,
DFS, connected components, cycle detection), BinarySearchTree, and BinaryMinHeap.
"""

from __future__ import annotations

from collections import deque
from typing import Dict, List, Optional, Sequence, Set, Tuple

MAX_VERTICES = 1_000
MAX_TREE_NODES = 10_000


class GraphAdjacencyList:
    """Directed/undirected, weighted/unweighted graph with deterministic sorted neighbors."""

    def __init__(self, directed: bool = False) -> None:
        self.directed = directed
        self._adj: Dict[str, Dict[str, float]] = {}

    def add_vertex(self, v: str) -> None:
        if not isinstance(v, str) or len(v) == 0:
            raise ValueError("Vertex label must be a non-empty string.")
        if v not in self._adj:
            if len(self._adj) >= MAX_VERTICES:
                raise MemoryError(f"Graph vertex limit {MAX_VERTICES} exceeded.")
            self._adj[v] = {}

    def add_edge(self, u: str, v: str, weight: float = 1.0) -> None:
        if isinstance(weight, bool) or not isinstance(weight, (int, float)):
            raise TypeError("Edge weight must be numeric.")
        self.add_vertex(u)
        self.add_vertex(v)
        self._adj[u][v] = float(weight)
        if not self.directed:
            self._adj[v][u] = float(weight)

    def vertices(self) -> List[str]:
        return sorted(self._adj.keys())

    def neighbors(self, u: str) -> List[str]:
        if u not in self._adj:
            raise KeyError(f"Vertex {u!r} not in graph.")
        return sorted(self._adj[u].keys())

    def has_edge(self, u: str, v: str) -> bool:
        return u in self._adj and v in self._adj[u]

    def to_adjacency_matrix(self) -> Tuple[List[str], List[List[Optional[float]]]]:
        verts = self.vertices()
        idx = {v: i for i, v in enumerate(verts)}
        n = len(verts)
        mat: List[List[Optional[float]]] = [[None] * n for _ in range(n)]
        for u in verts:
            for v, w in self._adj[u].items():
                mat[idx[u]][idx[v]] = w
        return verts, mat

    def bfs(self, start: str) -> Dict[str, object]:
        """Breadth-first search exploring neighbors in lexicographical order."""
        if start not in self._adj:
            raise KeyError(f"Start vertex {start!r} not in graph.")
        visited: Set[str] = {start}
        distances: Dict[str, int] = {start: 0}
        order: List[str] = []
        queue: deque[str] = deque([start])
        while queue:
            u = queue.popleft()
            order.append(u)
            for nb in self.neighbors(u):
                if nb not in visited:
                    visited.add(nb)
                    distances[nb] = distances[u] + 1
                    queue.append(nb)
        return {"order": order, "distances": distances, "reachable": sorted(visited)}

    def dfs_iterative(self, start: str) -> Dict[str, object]:
        """Iterative depth-first search matching lexicographical preorder discovery."""
        if start not in self._adj:
            raise KeyError(f"Start vertex {start!r} not in graph.")
        visited: Set[str] = set()
        order: List[str] = []
        stack: List[str] = [start]
        while stack:
            u = stack.pop()
            if u in visited:
                continue
            visited.add(u)
            order.append(u)
            for nb in reversed(self.neighbors(u)):
                if nb not in visited:
                    stack.append(nb)
        return {"order": order, "reachable": sorted(visited)}

    def connected_components(self) -> List[List[str]]:
        """Return sorted connected components of an undirected graph."""
        if self.directed:
            raise ValueError(
                "connected_components is defined for undirected graphs; use SCC for directed graphs."
            )
        visited: Set[str] = set()
        components: List[List[str]] = []
        for v in self.vertices():
            if v not in visited:
                comp = self.bfs(v)["reachable"]
                assert isinstance(comp, list)
                visited.update(comp)
                components.append(comp)
        return components

    def has_cycle(self) -> bool:
        """Detect cycles in directed (3-color DFS) or undirected (parent-tracking DFS) graphs."""
        if self.directed:
            color: Dict[str, int] = {v: 0 for v in self._adj}
            for start in self.vertices():
                if color[start] != 0:
                    continue
                stack: List[Tuple[str, int, List[str]]] = [(start, 0, self.neighbors(start))]
                color[start] = 1
                while stack:
                    u, i, nbs = stack[-1]
                    if i < len(nbs):
                        stack[-1] = (u, i + 1, nbs)
                        w = nbs[i]
                        if color[w] == 1:
                            return True
                        if color[w] == 0:
                            color[w] = 1
                            stack.append((w, 0, self.neighbors(w)))
                    else:
                        color[u] = 2
                        stack.pop()
            return False

        visited: Set[str] = set()
        for start in self.vertices():
            if start in visited:
                continue
            stack_u: List[Tuple[str, Optional[str]]] = [(start, None)]
            while stack_u:
                u, parent = stack_u.pop()
                if u in visited:
                    continue
                visited.add(u)
                for w in self.neighbors(u):
                    if w == u:
                        return True
                    if w not in visited:
                        stack_u.append((w, u))
                    elif w != parent:
                        return True
        return False


class BSTNode:
    __slots__ = ("key", "left", "right")

    def __init__(self, key: int) -> None:
        self.key = key
        self.left: Optional[BSTNode] = None
        self.right: Optional[BSTNode] = None


class BinarySearchTree:
    """Strict Binary Search Tree (left.key < node.key < right.key, duplicates ignored)."""

    def __init__(self) -> None:
        self.root: Optional[BSTNode] = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def insert(self, key: int) -> bool:
        if isinstance(key, bool) or not isinstance(key, int):
            raise TypeError("BST key must be an integer.")
        if self._size >= MAX_TREE_NODES:
            raise MemoryError(f"BST node limit {MAX_TREE_NODES} exceeded.")
        if self.root is None:
            self.root = BSTNode(key)
            self._size += 1
            return True
        curr = self.root
        while True:
            if key == curr.key:
                return False
            if key < curr.key:
                if curr.left is None:
                    curr.left = BSTNode(key)
                    self._size += 1
                    return True
                curr = curr.left
            else:
                if curr.right is None:
                    curr.right = BSTNode(key)
                    self._size += 1
                    return True
                curr = curr.right

    def contains(self, key: int) -> bool:
        if isinstance(key, bool) or not isinstance(key, int):
            raise TypeError("BST key must be an integer.")
        curr = self.root
        while curr is not None:
            if key == curr.key:
                return True
            curr = curr.left if key < curr.key else curr.right
        return False

    def height(self) -> int:
        """Height in edges: empty tree = -1, single-node tree = 0."""
        if self.root is None:
            return -1
        q: deque[Tuple[BSTNode, int]] = deque([(self.root, 0)])
        max_depth = 0
        while q:
            node, d = q.popleft()
            if d > max_depth:
                max_depth = d
            if node.left is not None:
                q.append((node.left, d + 1))
            if node.right is not None:
                q.append((node.right, d + 1))
        return max_depth

    def depth(self, key: int) -> int:
        curr = self.root
        d = 0
        while curr is not None:
            if key == curr.key:
                return d
            curr = curr.left if key < curr.key else curr.right
            d += 1
        raise KeyError(f"Key {key} not found in BST.")

    def preorder(self) -> List[int]:
        if self.root is None:
            return []
        out: List[int] = []
        stack: List[BSTNode] = [self.root]
        while stack:
            node = stack.pop()
            out.append(node.key)
            if node.right is not None:
                stack.append(node.right)
            if node.left is not None:
                stack.append(node.left)
        return out

    def inorder(self) -> List[int]:
        out: List[int] = []
        stack: List[BSTNode] = []
        curr = self.root
        while curr is not None or stack:
            while curr is not None:
                stack.append(curr)
                curr = curr.left
            node = stack.pop()
            out.append(node.key)
            curr = node.right
        return out

    def postorder(self) -> List[int]:
        if self.root is None:
            return []
        out: List[int] = []
        stack: List[Tuple[BSTNode, bool]] = [(self.root, False)]
        while stack:
            node, visited = stack.pop()
            if visited:
                out.append(node.key)
            else:
                stack.append((node, True))
                if node.right is not None:
                    stack.append((node.right, False))
                if node.left is not None:
                    stack.append((node.left, False))
        return out

    def verify_bst_invariant(self) -> bool:
        """Verify strict global BST ordering over all subtrees."""
        if self.root is None:
            return True
        stack: List[Tuple[BSTNode, Optional[int], Optional[int]]] = [(self.root, None, None)]
        while stack:
            node, low, high = stack.pop()
            if low is not None and node.key <= low:
                return False
            if high is not None and node.key >= high:
                return False
            if node.left is not None:
                stack.append((node.left, low, node.key))
            if node.right is not None:
                stack.append((node.right, node.key, high))
        return True


class BinaryMinHeap:
    """Zero-based array-backed binary min-heap (heap[k] <= heap[2k+1] and heap[2k+2])."""

    def __init__(self, items: Optional[Sequence[int]] = None) -> None:
        self._data: List[int] = []
        if items is not None:
            if len(items) > MAX_TREE_NODES:
                raise MemoryError("Heap size bound exceeded.")
            for x in items:
                if isinstance(x, bool) or not isinstance(x, int):
                    raise TypeError("Heap items must be integers.")
            self._data = list(items)
            for i in range(len(self._data) // 2 - 1, -1, -1):
                self._sift_down(i)

    def __len__(self) -> int:
        return len(self._data)

    def peek(self) -> int:
        if not self._data:
            raise IndexError("Cannot peek empty BinaryMinHeap.")
        return self._data[0]

    def push(self, value: int) -> None:
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("Heap item must be an integer.")
        if len(self._data) >= MAX_TREE_NODES:
            raise MemoryError("Heap size bound exceeded.")
        self._data.append(value)
        self._sift_up(len(self._data) - 1)

    def pop(self) -> int:
        if not self._data:
            raise IndexError("Cannot pop from empty BinaryMinHeap.")
        min_val = self._data[0]
        last = self._data.pop()
        if self._data:
            self._data[0] = last
            self._sift_down(0)
        return min_val

    def _sift_up(self, idx: int) -> None:
        while idx > 0:
            parent = (idx - 1) // 2
            if self._data[idx] < self._data[parent]:
                self._data[idx], self._data[parent] = self._data[parent], self._data[idx]
                idx = parent
            else:
                break

    def _sift_down(self, idx: int) -> None:
        n = len(self._data)
        while True:
            left = 2 * idx + 1
            right = 2 * idx + 2
            smallest = idx
            if left < n and self._data[left] < self._data[smallest]:
                smallest = left
            if right < n and self._data[right] < self._data[smallest]:
                smallest = right
            if smallest != idx:
                self._data[idx], self._data[smallest] = self._data[smallest], self._data[idx]
                idx = smallest
            else:
                break

    def verify_heap_invariant(self) -> bool:
        n = len(self._data)
        for k in range(n):
            left = 2 * k + 1
            right = 2 * k + 2
            if left < n and self._data[k] > self._data[left]:
                return False
            if right < n and self._data[k] > self._data[right]:
                return False
        return True


if __name__ == "__main__":
    g = GraphAdjacencyList(directed=False)
    for u, v in [("A", "B"), ("A", "C"), ("B", "D"), ("B", "E"), ("C", "F"), ("E", "F")]:
        g.add_edge(u, v)
    print("Campus BFS from A:", g.bfs("A"))
    print("Campus DFS from A:", g.dfs_iterative("A"))
    bst = BinarySearchTree()
    for k in [4, 2, 6, 1, 3, 5, 7]:
        bst.insert(k)
    print("Balanced BST inorder:", bst.inorder(), "height:", bst.height())
