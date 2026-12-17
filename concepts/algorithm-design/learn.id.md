# Perancangan dan Kebenaran Algoritma

**ID Konsep:** `computer-science.algorithms.algorithm-design`  
**Versi Sumber Bahasa Inggris:** `0.1.0` | **Tingkat Validasi:** `L0` (Draf Awal) | **Prasyarat:** `computer-science.fundamentals.representation`

---

## 1. Perumusan Masalah Komputasi dan Definisi Algoritma

Sebuah **masalah komputasi** mendefinisikan relasi matematis antara himpunan **masukan** (*input*) yang sah dan **keluaran** (*output*) yang benar melalui predikat yang dapat diverifikasi (`mit6006s2020`). **Algoritma** adalah prosedur komputasi berhingga, tegas, dan deterministik yang mengubah masukan sah menjadi keluaran yang benar. Donald Knuth mencatat lima sifat utama algoritma (`knuth1997taocp1`): **keterhinggaan** (*finiteness*), **ketegasan** (*definiteness*), **masukan**, **keluaran**, dan **efektivitas**.

| Artefak | Sifat | Cakupan Jaminan |
| :--- | :--- | :--- |
| **Algoritma** | Prosedur matematis abstrak (narasi atau pseudokode) | Dibuktikan benar untuk **seluruh** masukan sah yang tak berhingga banyaknya |
| **Implementasi** | Program nyata dalam bahasa pemrograman tertentu (mis. Python, C) | Terikat batas tumpukan rekursi, lebar bit bilangan bulat, dan pembulatan titik mengambang |
| **Hasil Pengujian Empiris** | Keluaran eksekusi pada sejumlah **berhingga** kasus uji | Dapat **menyanggah** kebenaran (menemukan kutu/bug), tetapi tidak pernah membuktikan kebenaran universal |

---

## 2. Prakondisi, Pascakondisi, Pseudokode, dan Strategi Bagi-dan-Taklukkan

Spesifikasi formal dinyatakan dengan **tripel Hoare** $\{P\}\; S\; \{Q\}$ (`hoare1969axiomatic`), dengan **prakondisi** $P$ (syarat sebelum $S$ berjalan) dan **pascakondisi** $Q$ (jaminan setelah $S$ berhenti). **Pseudokode** menyatakan alur kendali melalui **eksekusi sekuensial**, **logika kondisional**, **iterasi**, dan **rekursi**. Strategi **bagi-dan-taklukkan (*divide-and-conquer*)** memecah masalah berukuran $n$ menjadi submasalah sejenis yang lebih kecil (*Divide*), menyelesaikannya secara rekursif sampai kasus dasar (*Conquer*), lalu menggabungkan hasilnya (*Combine*) (`cormen2022introduction`; `black2020dads`).

---

## 3. Kebenaran Parsial, Terminasi, Invarian Perulangan, dan Induksi

Kebenaran formal terbagi menjadi **kebenaran parsial** (jika $P$ berlaku *dan* algoritma berhenti, maka $Q$ berlaku) dan **terminasi** (jika $P$ berlaku, algoritma pasti berhenti dalam langkah berhingga); gabungan keduanya adalah **kebenaran total** (`floyd1967assigning`; `hoare1969axiomatic`).

Pembuktian perulangan memakai **invarian perulangan (*loop invariant*)** $I$ dalam tiga tahap (`cormen2022introduction`):

1. **Inisialisasi:** $I$ benar tepat sebelum iterasi pertama.
2. **Pemeliharaan:** Jika $I$ dan syarat perulangan benar sebelum satu iterasi, maka $I$ tetap benar sesudah iterasi selesai.
3. **Terminasi:** Saat syarat perulangan menjadi salah, gabungan $I$ dan negasi syarat menghasilkan pascakondisi $Q$.

Terminasi dibuktikan melalui **varian terminasi** $v \in \mathbb{N}_0$ yang selalu turun tegas ($0 \le v_{\text{baru}} < v_{\text{lama}}$). Algoritma rekursif dibuktikan dengan **induksi matematika** lemah ($n-1 \to n$) atau induksi kuat (seluruh $k < n \to n$) (`lehman2015mathcs`; `erickson2019algorithms`).

**Contoh Terpandu — Algoritma Euclid untuk FPB (`EUCLID-GCD`):**

```text
EUCLID-GCD(a, b):
  Prakondisi: bilangan bulat a >= 0, b >= 0, tidak keduanya nol
  x <- a; y <- b
  selama y != 0:
      (x, y) <- (y, x mod y)
  kembalikan x
```

Untuk masukan `(252, 105)`, jejak eksekusinya adalah `(252, 105) -> (105, 42) -> (42, 21) -> (21, 0)` menghasilkan $\gcd(252, 105) = 21$ dalam 3 langkah. Invariannya adalah $\gcd(x, y) = \gcd(a, b)$ dan varian terminasinya adalah $y \in \mathbb{N}_0$ yang turun tegas karena $0 \le x \bmod y < y$.

---

## 4. Kesalahpahaman Umum, Asumsi, dan Batasan

1. **Mengira lulus banyak kasus uji sudah membuktikan kebenaran mutlak.** Pengujian hanya memeriksa sampel terbatas; pembuktian formal tetap diperlukan untuk kasus batas seperti input kosong atau `gcd(0, 0)`.
2. **Mengira invarian perulangan saja sudah menjamin terminasi.** Invarian hanya membuktikan kebenaran parsial; varian menurun non-negatif wajib diberikan secara terpisah.
3. **Mengira rekursi dan iterasi berbeda daya komputasinya.** Keduanya setara secara komputasional, namun rekursi dibatasi kedalaman tumpukan pemanggilan pada implementasi konkret.

Seluruh definisi, notasi, asumsi aritmetika eksak $\mathbb{Z}$, dan batas eksekusi aman (`MAX_SEQUENCE_LEN = 100.000`, `MAX_RECURSION_DEPTH = 1.000`) selaras dengan versi kanonis bahasa Inggris `0.1.0` (`L0`).
