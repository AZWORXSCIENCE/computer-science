# Representasi Data dan Komputasi

**ID Konsep:** `computer-science.fundamentals.representation`  
**Versi Sumber Bahasa Inggris:** `0.1.0` | **Tingkat Validasi:** `L0` (Draf Awal) | **Prasyarat:** `math.algebra.linear-equations`

---

## 1. Informasi, Data, Bit, dan Bita

Komputer digital memproses keadaan fisik diskret yang dimodelkan sebagai simbol biner `0` dan `1`. **Data** adalah deretan simbol mentah tanpa tafsir, sedangkan **informasi** muncul ketika konteks dan aturan pengkodean menetapkan maknanya (`bryant2016csapp`). Pola 8-bit `01000001` dapat berarti bilangan bulat tak bertanda 65, bilangan bertanda +65, atau karakter ASCII `'A'` bergantung pada konteks interpretasinya.

Claude Shannon merumuskan **bit** (*binary digit*) sebagai satuan dasar informasi: satu perangkat dengan dua keadaan stabil menyimpan 1 bit, dan $N$ perangkat independen memiliki $2^N$ keadaan atau kapasitas $\log_2(2^N) = N$ bit (`shannon1948mathematical`). Delapan bit dikelompokkan menjadi satu **bita** (*byte* atau oktet) yang menyediakan $2^8 = 256$ pola berbeda (`00000000` hingga `11111111`).

---

## 2. Sistem Bilangan Posisional (Biner, Desimal, Heksadesimal)

Dalam sistem bilangan posisional dengan basis $b \ge 2$, setiap bilangan bulat tak negatif $N \in \mathbb{N}_0$ ditulis sebagai deretan digit $d_{k-1} \dots d_1 d_0$ dengan $0 \le d_i < b$:

$$N = \sum_{i=0}^{k-1} d_i b^i$$

Desimal ($b = 10$) memakai digit `0–9`; biner ($b = 2$) memakai `0–1` sesuai sirkuit digital; dan heksadesimal ($b = 16$) memakai `0–9` serta `A–F` (bernilai 10–15). Karena $16 = 2^4$, setiap satu digit heksadesimal memetakan tepat 4 bit (*nibble*), sehingga 1 bita selalu ditulis ringkas sebagai 2 digit heksadesimal.

**Contoh Terpandu:** Ubah 42 (basis 10) ke biner dan heksadesimal. Pembagian berulang dengan 2 menghasilkan sisa dari bit paling tidak signifikan `0, 1, 0, 1, 0, 1`, sehingga $42_{10} = 101010_2$. Dikelompokkan per 4 bit dari kanan menjadi `0010 1010`, yakni `0x2A` ($2 \times 16 + 10 = 42$).

---

## 3. Bilangan Bulat Lebar-Tetap, Komplemen Dua, dan Luapan (Overflow)

Berbeda dari bilangan bulat abstrak $\mathbb{Z}$ yang tak terbatas, register perangkat keras berlebar tetap $w$ bit hanya menampung tepat $2^w$ nilai. Bilangan **tak bertanda (*unsigned*)** menjangkau $[0, 2^w - 1]$ (8-bit: 0 hingga 255), sedangkan bilangan **bertanda komplemen dua (*two's complement*)** memberi bobot negatif $-2^{w-1}$ pada bit paling kiri (`bryant2016csapp`):

$$B2T_w(\vec{x}) = -x_{w-1} 2^{w-1} + \sum_{i=0}^{w-2} x_i 2^i$$

Rentang komplemen dua $w$-bit adalah $[-2^{w-1}, 2^{w-1} - 1]$ (8-bit: -128 hingga 127), dengan representasi nol tunggal (`00000000`) dan rangkaian penjumlahan biner yang seragam dengan bilangan tak bertanda. Karena sifat asimetris $|T_{\min}| = T_{\max} + 1$, negasi -128 pada 8-bit kembali menghasilkan -128 (`10000000`). **Luapan (*overflow*)** terjadi saat hasil penjumlahan matematis keluar dari rentang representasi: pada komplemen dua 8-bit, $100 + 50 = 150 > 127$ menghasilkan bit `10010110` yang terbaca sebagai -106. Sebaliknya, tipe `int` di Python menggunakan presisi arbitrer perangkat lunak sehingga tidak mengalami pembungkusan modulo $2^w$.

---

## 4. Logika Boolean dan Gerbang Logika Dasar

Claude Shannon membuktikan kesetaraan aljabar Boolean dengan rangkaian sakelar listrik (`shannon1938symbolic`). Gerbang dasar atas $\{0, 1\}$ mencakup **NOT** ($\neg a$), **AND** ($a \land b$), **OR** ($a \lor b$), **XOR** ($a \oplus b$), serta **NAND** dan **NOR** (keduanya lengkap secara fungsional). **Penjumlah penuh 1-bit (*full adder*)** menggabungkan gerbang dasar untuk menjumlahkan bit $a, b$ dan simpanan masuk $c_{\text{in}}$:

$$s = (a \oplus b) \oplus c_{\text{in}}, \qquad c_{\text{out}} = (a \land b) \lor ((a \oplus b) \land c_{\text{in}})$$

---

## 5. Pengkodean Karakter: ASCII, Unicode, dan UTF-8

**ASCII (RFC 20)** menetapkan 128 titik kode 7-bit (`0x00–0x7F`; `cerf1969rfc20`). **Unicode (Versi 17.0.0 & 18.0.0)** menyediakan ruang `U+0000..U+10FFFF` bagi karakter abstrak lintas aksara dengan mengecualikan rentang surogat `U+D800..U+DFFF` dari nilai skalar Unicode (`unicode_v17`; `unicode2026v18`). **UTF-8 (RFC 3629)** mengkodekan setiap nilai skalar menjadi 1–4 bita yang kompatibel penuh dengan ASCII, bebas *endianness*, tersinkronisasi mandiri (bita lanjutan `10xxxxxx`), dan **wajib menolak** bentuk berlebih (*overlong* seperti `C0 AF`), surogat (`ED A0 80`), serta bita ilegal `C0–C1` dan `F5–FF` (`yergeau2003rfc3629`; `unicode_v17`). Contoh: `'A'` (`41`), `'é'` (`C3 A9`), `'€'` (`E2 82 AC`), `'😀'` (`F0 9F 98 80`).

---

## 6. Bilangan Titik Mengambang (Floating-Point) dan Galat Pembulatan

Standar **IEEE Std 754-2019** (`ieee754_2019`) mendefinisikan `binary32` (32-bit: 1 tanda, 8 eksponen bias 127, 23 pecahan) dan `binary64` (64-bit: 1 tanda, 11 eksponen bias 1023, 52 pecahan, presisi 53 bit) dengan nilai ternormalisasi:

$$V = (-1)^s \cdot (1 + f) \cdot 2^{E - \mathrm{bias}}$$

Format ini juga mencakup nol bertanda ($\pm 0$), bilangan subnormal, tak hingga ($\pm\infty$), dan `NaN`. Karena $1/10$ berulang tak hingga dalam biner, nilai 0.1 pada `binary64` (`roundTiesToEven`) tersimpan persis sebagai $3602879701896397 / 2^{55} \approx 0.10000000000000000555\dots$ (`python3docs_float`). Akibatnya, `0.1 + 0.2 == 0.3` bernilai `False`, sifat asosiatif penjumlahan dapat gagal (`(1e16 + (-1e16)) + 1.0 == 1.0` vs `1e16 + ((-1e16) + 1.0) == 0.0`), dan pengurangan dua angka hampir sama memicu pembatalan katastrofik (`goldberg1991floating`).

---

## 7. Pengantar Model Komputasi Abstrak dan Keterbatasan Representasi Digital

Ilmu komputer teoretis memodelkan komputasi secara independen dari perangkat keras melalui **Otomata Berhingga Deterministik (DFA)** $M = (Q, \Sigma, \delta, q_0, F)$ bermemori konstan (misalnya pengenal biner habis dibagi 3 dengan 3 keadaan) dan **Mesin Turing** berpita tak terbatas yang menurut Tesis Church–Turing menangkap seluruh fungsi yang dapat dihitung secara efektif (`turing1937computable`; `sipser2013computation`). Keterbatasan mendasar meliputi keterbatasan representasi bilangan real tak terhitung dalam bit berhingga, luapan register, galat pembulatan, serta adanya masalah yang tidak terputuskan (*undecidable*) seperti Masalah Pemberhentian.

---

## 8. Kesalahpahaman Umum, Asumsi, dan Batasan

1. **Mengira `float` identik dengan bilangan real $\mathbb{R}$.** `binary64` hanya memiliki kurang dari $2^{64}$ nilai diskret; gunakan toleransi terukur (`math.isclose`) bila membandingkan hasil titik mengambang.
2. **Mengira komplemen dua memiliki `+0` dan `-0`.** Hanya IEEE 754 yang memiliki nol bertanda; komplemen dua memiliki satu nol (`00...0`).
3. **Menyamakan karakter Unicode dengan 1 bita UTF-8.** Karakter non-ASCII membutuhkan 2–4 bita di UTF-8.

Seluruh asumsi teknis (1 bita = 8 bit, komplemen dua $w \ge 2$, IEEE 754-2019 `roundTiesToEven`, Unicode 17.0.0/18.0.0) dan batasan cakupan identik dengan versi kanonis bahasa Inggris `0.1.0`. Dokumen berstatus draf awal (`L0`) menunggu tinjauan pakar manusia.
