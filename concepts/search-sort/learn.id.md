# Pencarian dan Pengurutan

**ID Konsep:** `computer-science.algorithms.search-sort`  
**Versi Sumber Bahasa Inggris:** `0.1.0` | **Tingkat Validasi:** `L0` (Draf Awal) | **Prasyarat:** `computer-science.data-structures.linear`, `computer-science.algorithms.complexity`

---

## 1. Pencarian Linear dan Pencarian Biner

**Pencarian linear** memindai elemen dari awal hingga akhir tanpa syarat keterurutan ($\Theta(1)$ terbaik, $\Theta(n)$ terburuk, $(n+1)/2$ rata-rata dengan asumsi seragam $1/n$ pada elemen berbeda; `black2020dads`). **Pencarian biner** membelah interval aktif menjadi dua setiap langkah ($\le \lfloor \log_2 n \rfloor + 1$ perbandingan, $O(\log n)$ waktu, $O(1)$ ruang iteratif), tetapi menuntut dua syarat mutlak: (1) urutan sudah **terurut monoton** dan (2) mendukung **akses acak $O(1)$** (pada senarai berantai tetap melambat menjadi $O(n)$). Gunakan rumus titik tengah aman-luapan `mid = lo + (hi - lo) // 2` (`black2020dads`; `python3docs_bisect`).

---

## 2. Pengurutan, Stabilitas, *In-Place*, dan Matriks Perbandingan

Algoritma pengurutan wajib memenuhi dua pascakondisi: hasil **terurut tidak menurun** dan merupakan **permutasi persis** dari masukan. **Stabilitas** menjaga urutan relatif elemen berkunci sama (dijamin oleh Timsort Python; `python3docs_sorting`), sedangkan ***in-place*** membatasi memori kerja tambahan pada $O(1)$ atau tumpukan $O(\log n)$.

| Algoritma | Terbaik | Rata-Rata | Terburuk | Ruang Tambahan | Stabil? | *In-Place*? |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| *Bubble Sort* (adaptif) | $\Theta(n)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $O(1)$ | Ya | Ya |
| *Selection Sort* | $\Theta(n^2)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $O(1)$ | Tidak | Ya |
| *Insertion Sort* | $\Theta(n)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $O(1)$ | Ya | Ya |
| *Merge Sort* | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n)$ | Ya | Tidak |
| *Quicksort* | $\Theta(n \log n)$ | $\Theta(n \log n)$* | $\Theta(n^2)$ | $O(\log n)$ | Tidak | Ya |
| *Heapsort* | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $O(1)$ | Tidak | Ya |

*\*Di bawah asumsi permutasi masukan atau pemilihan pivot acak seragam (`hoare1962quicksort`).*

---

## 3. Batas Bawah $\Omega(n \log n)$ dan Prinsip Tidak Ada Algoritma Universal

Pohon keputusan biner untuk pengurutan berbasis perbandingan pasangan atas $n$ kunci berbeda harus memiliki sedikitnya $n!$ daun, sehingga tinggi kasus terburuk memenuhi $h \ge \lceil \log_2(n!) \rceil = \Omega(n \log n)$ ($n = 8 \implies \ge 16$; $n = 64 \implies \ge 296$; `cormen2022introduction`, Bab 8.1). Batas ini tidak berlaku bagi algoritma non-perbandingan seperti *Counting Sort* atau *Radix Sort* pada domain bilangan bulat terbatas.

**Tidak ada satu pun algoritma yang optimal untuk semua masukan dan lingkungan:** *Insertion Sort* unggul pada data kecil atau hampir terurut (7 perbandingan pada $n=8$ terurut dibanding 12 pada *Merge Sort* dan 27 pada *Heapsort*); *Merge Sort* dan **Timsort** menjamin stabilitas; *Heapsort* menggabungkan batas terburuk $\Theta(n \log n)$ dengan ruang $O(1)$; dan **Introsort** memadukan ketiganya.

---

## 4. Kesalahpahaman Umum, Asumsi, dan Batasan

1. **Mengira tidak ada algoritma pengurutan lebih cepat dari $O(n \log n)$.** Keliru untuk pengurutan non-perbandingan pada kunci berrentang terbatas.
2. **Mengira cukup memeriksa keluaran terurut untuk membuktikan pengurutan benar.** Keliru: harus turut memeriksa keutuhan multiset elemen masukan.

Seluruh asumsi (urutan total konsisten tanpa `NaN`, batas `MAX_SORT_N = 10.000`) identik dengan versi kanonis bahasa Inggris `0.1.0` (`L0`).
