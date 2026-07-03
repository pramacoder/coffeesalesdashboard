# Rencana Proyek Akhir (UAS) Business Intelligence
## Topik: Coffee Shop Sales Analytics Dashboard & Market Basket Analysis

Dokumen ini berisi rencana kerja, arsitektur sistem, rancangan layout dashboard, serta sistematika penulisan paper ilmiah untuk proyek individu Mata Kuliah Business Intelligence.

---

## 1. Ringkasan Proyek
* **Studi Kasus:** Analisis Performa Penjualan Kedai Kopi (Coffee Shop Sales)
* **Sumber Data:** Data Sekunder - *Coffee Sales Dataset oleh navjotkaushal* (Kaggle)
* **Metode Komputasi:** Algoritma Apriori (*Market Basket Analysis*) untuk strategi *Cross-Selling*
* **Deliverables Utama:** 1. Kode Aplikasi Dashboard (Streamlit)
  2. Database Relasional (SQLite Lokal)
  3. Laporan Ilmiah (Draf Jurnal)
  4. Slide Presentasi

---

## 2. Arsitektur Data & Teknologi
Sistem dibangun menggunakan pendekatan modern data stack yang ringan namun powerful agar mudah diimplementasikan dan dideploy:

```
[ Kaggle CSV Dataset ] 
          │
          ▼
[ SQLite Database ] ──(SQL Query)──► [ Python (Pandas / Mlxtend) ]
                                                    │
                                                    ▼
[ Cloud Deployment (Streamlit Cloud) ] ◄── [ Streamlit Web Dashboard ]
```

* **Database:** SQLite yang disimpan secara lokal di dalam folder proyek untuk menyimpan data transaksi secara terstruktur.
* **Pemrosesan Data & Machine Learning:** Python dengan pustaka `pandas` (manipulasi data) dan `mlxtend` (implementasi Algoritma Apriori).
* **Visualisasi & Antarmuka:** **Streamlit** bersama `plotly` untuk menghasilkan grafik interaktif yang dinamis.
* **Deployment:** Aplikasi web akan di-host secara online melalui **Streamlit Community Cloud** agar siap dipresentasikan kapan saja dan menghindari limitasi file statis.

---

## 3. Rancangan Desain Layout Dashboard
Dashboard dirancang mengikuti prinsip *Data Storytelling*, bergerak dari indikator makro menuju detail mikro dan kecerdasan buatan.

### Fitur Sidebar (Global Filter)
* **Filter Waktu/Tanggal:** Memungkinkan pengguna untuk memilih rentang tanggal tertentu atau waktu spesifik (misal: shift pagi/siang). Semua visualisasi di dashboard akan diperbarui secara dinamis berdasarkan filter ini.

### Bagian 1: Ringkasan Eksekutif (Top KPI Scorecards)
Ditempatkan di bagian paling atas dalam bentuk metrik angka besar:
* **Total Revenue:** Penjualan kotor dalam periode tertentu.
* **Total Orders:** Jumlah nota/transaksi unik yang berhasil dicatat.
* **Total Items Sold:** Kuantitas produk (makanan/minuman) yang terjual.
* **Average Order Value (AOV):** Rata-rata nilai pengeluaran pelanggan per transaksi ($AOV = \frac{Total\,Revenue}{Total\,Orders}$).

### Bagian 2: Analisis Tren & Waktu Operasional (Membantu Manajemen Shift)
* **Tren Pendapatan Berkala (Line Chart):** Sumbu X (Waktu/Tanggal), Sumbu Y (Pendapatan). Menunjukkan performa penjualan dari hari ke hari atau bulan ke bulan.
* **Analisis Jam Sibuk / Peak Hours (Vertical Bar Chart):** Sumbu X (Jam Operasional, misal: 07:00 - 22:00), Sumbu Y (Jumlah Transaksi). Digunakan untuk optimasi jumlah staf barista di jam-jam padat.

### Bagian 3: Analisis Performa Produk & Menu
* **Kontribusi Kategori (Donut Chart):** Menampilkan persentase segmentasi penjualan produk makro (misal: *Coffee, Tea, Bakery, Merchandise*).
* **Top 5 Best-Selling Products (Horizontal Bar Chart):** Menampilkan 5 item spesifik yang paling banyak terjual secara kuantitas untuk memantau inventaris stok bahan baku utama.

### Bagian 4: Insight Kecerdasan Bisnis (Metode Komputasi)
Menampilkan output dari Algoritma Apriori secara interaktif:
* **Tabel Rekomendasi Bundling Produk:**
  * Kolom: *Item Dibeli (Antecedent)* | *Item Pasangan (Consequent)* | *Confidence Score (%)* | *Support Score (%)*
* **Dynamic Insight Box:** Narasi teks otomatis yang memberikan rekomendasi konkret, contoh: *"Berdasarkan analisis keranjang belanja, terdapat keyakinan sebesar 65% bahwa pelanggan yang membeli Latte juga akan membeli Almond Croissant. Direkomendasikan untuk membuat paket promo 'Morning Combo' pada jam 08:00 - 10:00."*

---

## 4. Sistematika Penulisan Paper (Draf Jurnal)
Penulisan draf jurnal ilmiah disesuaikan dengan template yang diberikan, terbagi menjadi beberapa bab esensial:

1. **Abstrak & Abstract:** Ringkasan singkat mengenai latar belakang masalah kedai kopi, metode Apriori yang digunakan, hasil visualisasi, dan dampak bisnis yang dihasilkan.
2. **Pendahuluan:** * Latar belakang pentingnya Business Intelligence pada industri F&B yang kompetitif.
   * Rumusan masalah: bagaimana mengoptimalkan pengaturan jam kerja staf dan meningkatkan penjualan lintas produk (*cross-selling*).
   * Tujuan penelitian.
3. **Tinjauan Pustaka:** Teori dasar mengenai Business Intelligence, Visualisasi Data, Dashboard Manajemen, serta cara kerja Algoritma Apriori (*Support, Confidence, Lift*).
4. **Metodologi Penelitian:** * Penjelasan data sekunder yang digunakan (variabel, jumlah baris).
   * Tahapan rekayasa data: pembersihan data, pemindahan data ke SQLite lokal, hingga pemrosesan algoritma di Python.
   * Rancangan arsitektur sistem.
5. **Hasil dan Pembahasan:**
   * Analisis deskriptif berupa tangkapan layar (*screenshot*) visualisasi dashboard Streamlit beserta penjelasan maknanya.
   * Analisis asosiasi berupa aturan (*rules*) yang dihasilkan oleh algoritma Apriori.
   * Strategi bisnis yang diusulkan berdasarkan data.
6. **Kesimpulan dan Saran:** Kesimpulan dari hasil evaluasi data penjualan serta saran pengembangan sistem atau strategi operasional kedai kopi di masa mendatang.

---

## 5. Rencana Jadwal Kerja (Timeline Eksekusi)

| Tahap | Aktivitas | Target Luaran |
| :--- | :--- | :--- |
| **Tahap 1** | Unduh dataset dari Kaggle dan rancang skema tabel database di **SQLite**. Impor CSV ke SQLite lokal. | Database siap digunakan & terisi data |
| **Tahap 2** | Buat Jupyter Notebook untuk eksperimen pembersihan data, Exploratory Data Analysis (EDA), dan implementasi algoritma **Apriori** menggunakan `mlxtend`. | Notebook analitik & model asosiasi selesai |
| **Tahap 3** | Bangun antarmuka dashboard menggunakan **Streamlit** dan hubungkan dengan database serta script analitik. | Dashboard lokal berjalan dengan baik |
| **Tahap 4** | Lakukan deployment aplikasi ke platform cloud (**Streamlit Community Cloud**) dan uji coba link URL publik. | Aplikasi web online & interaktif |
| **Tahap 5** | Susun laporan draf jurnal ilmiah berdasarkan hasil visualisasi dan insight dari aplikasi dashboard. | Dokumen Paper/Makalah final selesai |
| **Tahap 6** | Pembuatan slide presentasi dan latihan demonstrasi dashboard untuk UAS. | Kesiapan presentasi 100% |