# Linear Data Structures

**Concept ID:** `computer-science.data-structures.linear`  
**Version:** `0.1.0` | **Validation Level:** `L0` (Preliminary Draft) | **Prerequisites:** `computer-science.algorithms.algorithm-design`, `computer-science.algorithms.complexity`

---

## 1. Abstraction: Abstract Data Types (ADTs) vs. Concrete Data Structures

Software engineering and data structure theory separate **what** logical operations a collection offers from **how** those operations are realized in memory (`shaffer2013dsa`, Sec. 1.2; `black2020dads`, `abstractDataType`; `mit6006s2020`, Lec. 2). An **Abstract Data Type (ADT)** defines a logical domain, operations, and behavioral axioms (e.g., Sequence/List, Stack, Queue, Deque) without prescribing memory layout. A **concrete data structure** chooses a specific memory layout—such as a static array, dynamic array, circular ring buffer, or linked nodes—and implements those operations accordingly. The same Queue ADT suffers $\Theta(n)$ `dequeue` when backed by a naive Python `list.pop(0)` (shifting every remaining item; `python3docs_collections`), yet executes `dequeue` in $\Theta(1)$ when backed by a circular array or linked list.

---

## 2. Contiguous vs. Linked Memory Representations

A **static array** reserves a contiguous block of $c$ slots of fixed stride $s$ bytes so element $A[i]$ maps directly to $\mathrm{addr}(A[i]) = \mathrm{base}(A) + i \cdot s$, providing $\Theta(1)$ random access and high CPU cache locality (`cormen2022introduction`, Ch. 10; `knuth1997taocp1`, Ch. 2), but fixed capacity and $\Theta(n)$ shifts on front/middle updates. A **dynamic array** wraps a contiguous buffer with logical size $n \le c$ and doubles capacity ($c \to 2c$) upon overflow; although individual resizes copy $\Theta(n)$ elements, geometric doubling achieves **$\Theta(1)$ amortized `append`** (`tarjan1985amortized`; `cormen2022introduction`, Ch. 16).

A **singly linked list** allocates non-contiguous nodes `(value, next)` with `head` and `tail` pointers, avoiding resize copies and enabling $\Theta(1)$ front/back append and front deletion, at the expense of $\Theta(n)$ index traversal, per-node pointer overhead, and weaker spatial cache locality. A **doubly linked list** stores `(value, prev, next)` and enforces pointer symmetry (`node.next.prev is node`), enabling worst-case $\Theta(1)$ updates at **both** ends and at any known node reference.

---

## 3. Stacks, Queues, and Double-Ended Queues (Deques)

Restricted linear ADTs tailor interfaces to canonical access patterns: **Stacks (LIFO)** expose `push`, `pop`, and `peek` at one end (ideal for call frames, parsing, and iterative DFS); **Queues (FIFO)** expose `enqueue` at the rear and `dequeue`/`front` at the front (ideal for BFS and scheduling, efficiently implemented via a modulo wraparound **circular array** or linked list); and **Deques** support $O(1)$ insertion and deletion at both ends (realized via doubly linked lists or block buffers such as Python's `collections.deque`, which delivers $O(1)$ end operations and $O(n)$ middle indexing; `python3docs_collections`).

---

## 4. Implementation-Grounded Complexity Comparison

*(Assumptions: word-RAM model; dynamic array doubles by factor 2 without shrinking; linked lists store both `head` and `tail` pointers; index operations take integer index $i$, not a direct node reference.)*

| Structure | `get(i)` | Front Insert | Back Insert | Front Delete | Back Delete | Value Search | Extra Memory Overhead |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| Static Array | $\Theta(1)$ | $\Theta(n)$* | $\Theta(1)$* | $\Theta(n)$ | $\Theta(1)$ | $\Theta(n)$ | Fixed unused slots |
| Dynamic Array | $\Theta(1)$ | $\Theta(n)$ | $\Theta(1)$ amort. / $\Theta(n)$ worst | $\Theta(n)$ | $\Theta(1)$ | $\Theta(n)$ | $O(n)$ slack ($c < 2n$) |
| Singly Linked List (`head`+`tail`) | $\Theta(n)$ | $\Theta(1)$ | $\Theta(1)$ | $\Theta(1)$ | $\Theta(n)$ | $\Theta(n)$ | 1 pointer per node |
| Doubly Linked List (`head`+`tail`) | $\Theta(n)$ | $\Theta(1)$ | $\Theta(1)$ | $\Theta(1)$ | $\Theta(1)$ | $\Theta(n)$ | 2 pointers per node |
| Circular Array Queue | N/A | N/A | $\Theta(1)$ amort. (`enqueue`) | $\Theta(1)$ (`dequeue`) | N/A | N/A | $O(n)$ slack |
| Linked Deque (DLL) | $\Theta(n)$ | $\Theta(1)$ | $\Theta(1)$ | $\Theta(1)$ | $\Theta(1)$ | $\Theta(n)$ | 2 pointers per node |

*\*Only when unused capacity remains; impossible once full.*

---

## 5. Introduction to Amortized Complexity

**Amortized analysis** bounds the average cost per operation across *any worst-case sequence* of operations (`tarjan1985amortized`; `cormen2022introduction`, Ch. 16). Unlike probabilistic average-case analysis, it makes zero distributional assumptions. Tracing `DynamicArray` from capacity 1 confirms exact writes: 31 writes for 16 appends (`1.9375` writes/append), peaking at 48 writes for 17 appends (`2.8235` writes/append right after doubling from 16 to 32), and 2,023 writes across 1,000 appends (`2.023` writes/append)—always strictly below 3.0.

---

## 6. Common Misconceptions, Assumptions, and Limitations

1. **"Amortized $O(1)$ means fast on average for random inputs."** False: it is a deterministic worst-case sequence bound. However, hard real-time systems intolerant of occasional $\Theta(n)$ resize spikes prefer worst-case $O(1)$ linked buffers or incremental resizing.
2. **"Linked lists always beat arrays on insertion."** False: locating index $i$ still takes $\Theta(i)$ traversal, and contiguous arrays benefit substantially from CPU cache lines.
3. **"Python `list` is a linked list."** False: CPython `list` is a dynamic array; use `collections.deque` for FIFO queues (`python3docs_collections`).

**Assumptions & Limitations:** Educational `DynamicArray` omits automatic shrinking (which requires halving at load factor $1/4$, not $1/2$, to prevent resize thrashing), and bounds capacity at `MAX_CAPACITY = 100,000`. Thread-safe concurrent queues and lock-free ring buffers lie outside introductory scope.
