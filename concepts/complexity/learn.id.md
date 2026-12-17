# Kompleksitas Waktu dan Ruang

**ID Konsep:** `computer-science.algorithms.complexity`  
**Versi Sumber Bahasa Inggris:** `0.1.0` | **Tingkat Validasi:** `L0` (Draf Awal) | **Prasyarat:** `computer-science.algorithms.algorithm-design`, `math.functions.linear-functions`

---

## 1. Ukuran Masukan, Model Biaya, dan Kompleksitas vs. Waktu Eksekusi

Mengukur waktu eksekusi dalam detik tercampur dengan kecepatan prosesor, kompilator, *cache*, dan jadwal sistem operasi. **Kompleksitas komputasi** mengukur pertumbuhan jumlah operasi dasar secara matematis sebagai fungsi dari **ukuran masukan** $n$ pada model **word-RAM** (operasi dasar pada kata $w$-bit dengan $w \ge \log_2 n$ berbiaya $O(1)$; `cormen2022introduction`; `mit6006s2020`). **Kompleksitas waktu** menghitung operasi dasar, sedangkan **kompleksitas ruang tambahan (*auxiliary space*)** menghitung memori kerja ekstra termasuk tumpukan rekursi, di luar ruang masukan asli.

---

## 2. Notasi Asimtotik ($O$, $\Omega$, $\Theta$) dan Kelas Pertumbuhan

Notasi asimtotik membandingkan laju pertumbuhan saat $n \to \infty$ tanpa bergantung pada konstanta mesin (`knuth1976bigomicron`): **Big $O$** menyatakan batas atas ($0 \le f(n) \le c\,g(n)$ untuk $n \ge n_0$), **Big $\Omega$** menyatakan batas bawah ($0 \le c\,g(n) \le f(n)$), dan **Big $\Theta$** menyatakan batas ketat (sekaligus $O$ dan $\Omega$).

| Kelas | Notasi | Pola Algoritma | Operasi Terverifikasi pada $n = 16$ |
| :--- | :--- | :--- | :---: |
| Konstan | $\Theta(1)$ | Akses langsung indeks larik | 1 |
| Logaritmik | $\Theta(\log n)$ | Pembagian dua / pencarian biner ($\lfloor \log_2 n \rfloor + 1$) | 5 |
| Linear | $\Theta(n)$ | Pemindaian satu lintasan | 16 |
| Linearitmik | $\Theta(n \log n)$ | Penggabungan (*merge*) bagi-dan-taklukkan | 64 |
| Kuadratik (Polinomial) | $\Theta(n^2)$ | Semua pasangan tak terurut $\binom{n}{2}$ | 120 |
| Eksponensial | $2^{\Theta(n)}$ | Enumerasi himpunan bagian ($2^n$) | 65.536 |

---

## 3. Analisis Kasus Terbaik, Kasus Rata-Rata, dan Kasus Terburuk

Kasus terbaik meminimalkan operasi, kasus terburuk memaksimalkan operasi (jaminan mutlak), dan **kasus rata-rata hanya bermakna jika distribusi probabilitas masukan dinyatakan eksplisit**. Pada pencarian linear dengan $n$ elemen berbeda, jika target pasti ada dan berpeluang seragam $1/n$ pada setiap indeks, rata-ratanya tepat $(n + 1)/2$ (untuk $n = 100$ menghasilkan 50,5 perbandingan).

---

## 4. Relasi Rekurensi Dasar dan Pertukaran Waktu–Ruang (*Time–Space Trade-Off*)

Relasi rekurensi seperti $T(n) = a\,T(n/b) + f(n)$ diselesaikan melalui substitusi, pohon rekursi, atau **Teorema Master** (`cormen2022introduction`, Bab 4): $T(n) = T(n/2) + \Theta(1) \implies \Theta(\log n)$, $T(n) = 2T(n/2) + \Theta(n) \implies \Theta(n \log n)$, dan $T(n) = 2T(n-1) + \Theta(1) \implies \Theta(2^n)$.

Pada contoh pertukaran waktu–ruang untuk $F(20) = 6.765$: rekursi naif membutuhkan **21.891 pemanggilan** ($O(\phi^n)$ waktu, $\Theta(n)$ tumpukan), memoisasi menekan biaya menjadi **39 pemanggilan** ($\Theta(n)$ waktu) dengan tabel 21 entri ($\Theta(n)$ ruang), sedangkan iterasi dua variabel cukup dengan **19 penjumlahan** dan **2 variabel bantu** ($\Theta(1)$ ruang). Untuk deteksi duplikat pada 50 angka unik, perulangan bersarang memerlukan 1.225 perbandingan ($\Theta(n^2)$ waktu, $\Theta(1)$ ruang), sedangkan himpunan hash memerlukan 50 pemeriksaan (ekspektasi $\Theta(n)$ waktu di bawah asumsi *hashing* seragam, $\Theta(n)$ ruang).

---

## 5. Kesalahpahaman Umum, Asumsi, dan Batasan

1. **Mengira Big $O$ selalu berarti kasus terburuk dan Big $\Omega$ kasus terbaik.** Keliru: $O, \Omega, \Theta$ adalah batas matematis bagi fungsi biaya apa pun.
2. **Mengabaikan faktor konstanta pada $n$ kecil serta lokalitas *cache*.** Analisis asimtotik mengabaikan hierarki *cache* CPU dan konstanta mesin sehingga harus dilengkapi profil empiris bila merancang sistem nyata.

Seluruh asumsi model word-RAM, distribusi probabilitas, dan batasan selaras penuh dengan versi kanonis bahasa Inggris `0.1.0` (`L0`).
