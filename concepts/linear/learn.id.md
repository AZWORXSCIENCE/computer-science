# Struktur Data Linear

**ID Konsep:** `computer-science.data-structures.linear`  
**Versi Sumber Bahasa Inggris:** `0.1.0` | **Tingkat Validasi:** `L0` (Draf Awal) | **Prasyarat:** `computer-science.algorithms.algorithm-design`, `computer-science.algorithms.complexity`

---

## 1. Tipe Data Abstrak (ADT) vs. Implementasi Konkret

Ilmu komputer memisahkan **Tipe Data Abstrak (*Abstract Data Type*, ADT)**—spesifikasi operasi dan perilaku logis—dari **struktur data konkret** yang menentukan tata letak memori dan algoritma (`shaffer2013dsa`; `black2020dads`). ADT **Antrean (*Queue*)** (aturan FIFO) berbiaya $\Theta(n)$ untuk `dequeue` jika diimplementasikan secara naif dengan `list.pop(0)` di Python, namun mencapai $\Theta(1)$ jika dibangun di atas larik melingkar atau senarai berantai (`python3docs_collections`).

---

## 2. Representasi Memori: Larik vs. Senarai Berantai serta ADT Terbatas

**Larik statis** menyimpan elemen secara berdekatan dengan alamat langsung $\mathrm{addr}(A[i]) = \mathrm{base}(A) + i \cdot s$ ($\Theta(1)$ akses acak, ramah *cache*), tetapi kapasitasnya tetap. **Larik dinamis** menggandakan kapasitas ($c \to 2c$) saat penuh sehingga `append` berbiaya $\Theta(1)$ teramortisasi. **Senarai berantai tunggal** (`head` + `tail`) menghindari penyalinan saat tumbuh, namun akses indeks acak dan hapus belakang berbiaya $\Theta(n)$. **Senarai berantai ganda** menyimpan penunjuk `prev` dan `next` untuk operasi $\Theta(1)$ di kedua ujung. Dari fondasi ini dibangun **Tumpukan (*Stack*, LIFO)**, **Antrean (*Queue*, FIFO)** (termasuk larik melingkar dengan aritmetika modulo `(head + size) mod capacity`), dan **Antrean Berujung Ganda (*Deque*)** (`collections.deque` di Python).

| Struktur (Asumsi: `head`+`tail`, faktor ganda 2) | `get(i)` | Sisip Depan | Sisip Belakang | Hapus Depan | Hapus Belakang | Pencarian Nilai |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Larik Statis | $\Theta(1)$ | $\Theta(n)$ | $\Theta(1)$ | $\Theta(n)$ | $\Theta(1)$ | $\Theta(n)$ |
| Larik Dinamis | $\Theta(1)$ | $\Theta(n)$ | $\Theta(1)$ amort. | $\Theta(n)$ | $\Theta(1)$ | $\Theta(n)$ |
| Senarai Berantai Tunggal | $\Theta(n)$ | $\Theta(1)$ | $\Theta(1)$ | $\Theta(1)$ | $\Theta(n)$ | $\Theta(n)$ |
| Senarai Berantai Ganda | $\Theta(n)$ | $\Theta(1)$ | $\Theta(1)$ | $\Theta(1)$ | $\Theta(1)$ | $\Theta(n)$ |
| Antrean Larik Melingkar | N/A | N/A | $\Theta(1)$ amort. | $\Theta(1)$ | N/A | N/A |
| *Deque* Berantai (DLL) | $\Theta(n)$ | $\Theta(1)$ | $\Theta(1)$ | $\Theta(1)$ | $\Theta(1)$ | $\Theta(n)$ |

---

## 3. Pengantar Kompleksitas Teramortisasi, Kesalahpahaman, dan Batasan

**Analisis teramortisasi** (`tarjan1985amortized`) merata-ratakan biaya pada *urutan operasi kasus terburuk* tanpa asumsi probabilitas masukan. Pada `DynamicArray` mulai kapasitas 1, 1.000 `append` melakukan 10 pengubahan ukuran dan 2.023 penulisan (`2,023` penulisan/operasi; memuncak di `2,8235` pada $n = 17$), selalu ketat di bawah batas 3. Kesalahpahaman umum meliputi mengira `list` Python adalah senarai berantai, menyamakan biaya teramortisasi dengan kasus rata-rata acak, dan mengira sisipan indeks pada senarai berantai selalu $O(1)$. Seluruh asumsi dan batas kapasitas (`MAX_CAPACITY = 100.000`) identik dengan versi kanonis bahasa Inggris `0.1.0` (`L0`).
