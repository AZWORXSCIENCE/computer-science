# Pohon dan Graf

**ID Konsep:** `computer-science.data-structures.trees-graphs`  
**Versi Sumber Bahasa Inggris:** `0.1.0` | **Tingkat Validasi:** `L0` (Draf Awal) | **Prasyarat:** `computer-science.data-structures.linear`

---

## 1. Graf, Representasi, dan Penelusuran (BFS & DFS)

**Graf** $G = (V, E)$ terdiri atas himpunan berhingga **simpul** $V$ dan **sisi** $E$ (`munir2024matdis`; `cormen2022introduction`), dapat **berarah** atau **tak berarah** ($\sum_{v \in V} \deg(v) = 2|E|$) serta **berbobot** atau **tak berbobot**, dengan konsep **lintasan**, **siklus**, dan **komponen terhubung**.

| Metrik | Daftar Ketetanggaan (*Adjacency List*) | Matriks Ketetanggaan (*Adjacency Matrix*) |
| :--- | :---: | :---: |
| Ruang Memori | $\Theta(|V| + |E|)$ | $\Theta(|V|^2)$ |
| Cek Sisi $(u, v)$ | $O(\deg(u))$ | $\Theta(1)$ |
| Penelusuran BFS / DFS | $\Theta(|V| + |E|)$ | $\Theta(|V|^2)$ |
| Penggunaan Utama | Graf jarang (*sparse*) | Graf padat (*dense*) |

Pada graf fiktif Jaringan Stasiun Kampus (`A-B, A-C, B-D, B-E, C-F, E-F`), **BFS** (antrean FIFO) menelusuri lapis demi lapis dari `A` (`['A', 'B', 'C', 'D', 'E', 'F']`, jarak `{A:0, B:1, C:1, D:2, E:2, F:2}`) dan menjamin lintasan terpendek tak berbobot; **DFS** (tumpukan LIFO) menelusuri sedalam mungkin (`['A', 'B', 'D', 'E', 'F', 'C']`) serta mendeteksi siklus (3-warna pada graf berarah, pelacakan induk pada graf tak berarah).

---

## 2. Pohon, Pohon Pencarian Biner (BST), dan *Binary Heap*

**Pohon** adalah graf tak berarah terhubung tanpa siklus ($|E| = |V| - 1$). Dengan konvensi sisi, kedalaman akar = 0, tinggi pohon kosong = -1, dan tinggi pohon satu simpul = 0. **Pohon biner umum** tidak mengatur urutan kunci, sedangkan **Pohon Pencarian Biner (BST)** menjaga invarian global seluruh subpohon kiri $<$ simpul $<$ seluruh subpohon kanan (`munir2024matdis`). Memasukkan `[4, 2, 6, 1, 3, 5, 7]` membentuk BST seimbang setinggi 2 ($\Theta(\log n)$), sedangkan urutan `[1..7]` menghasilkan BST tidak seimbang setinggi 6 ($\Theta(n)$). Penelusuran BST seimbang menghasilkan *preorder* `[4, 2, 1, 3, 6, 5, 7]`, *inorder* terurut `[1, 2, 3, 4, 5, 6, 7]`, dan *postorder* `[1, 3, 2, 5, 7, 6, 4]`.

***Binary min-heap*** adalah pohon biner lengkap pada larik berindeks 0 (`heap[k] <= heap[2k+1]` dan `heap[k] <= heap[2k+2]`; `python3docs_heapq`): `peek` berbiaya $\Theta(1)$, `push`/`pop` $O(\log n)$, dan pembangunan dari bawah ke atas (*Floyd build-heap*) hanya memakan waktu linear $\Theta(n)$.

---

## 3. Kesalahpahaman Umum, Asumsi, dan Batasan

1. **Mengira pengecekan lokal anak kiri/kanan cukup memvalidasi BST.** Keliru: invarian BST bersifat global atas seluruh subpohon.
2. **Mengira BFS menemukan lintasan terpendek pada graf berbobot sembarang.** Keliru: BFS hanya menjamin lintasan terpendek berdasarkan jumlah sisi (tak berbobot).
3. **Mengira pembangunan *heap* selalu $\Theta(n \log n)$.** Keliru: pembangunan *bottom-up* berbiaya linear $\Theta(n)$.

Seluruh asumsi dan batas implementasi (`MAX_VERTICES = 1.000`, `MAX_TREE_NODES = 10.000`) selaras dengan versi kanonis bahasa Inggris `0.1.0` (`L0`).
