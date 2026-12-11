# PROPOSAL PENGEMBANGAN WEBSITE OPERIN

### Platform Jual Beli Barang Antarmahasiswa Universitas Indonesia

## DAFTAR ISI

1.  Pendahuluan\
    1.1 Latar Belakang\
    1.2 Tujuan Pengembangan\
    1.3 Sasaran Pengguna\
2.  Gambaran Umum Produk\
    2.1 Deskripsi Operin\
    2.2 Konsep dan Alur Penggunaan\
    2.3 Teknologi yang Digunakan\
3.  Rancangan dan Spesifikasi Fitur\
    3.1 Beranda (Homepage)\
    3.2 Jelajah Barang (Product Exploration)\
    3.3 Detail Produk (Product Detail)\
    3.4 Jual Barang (Sell Product)\
    3.5 Keranjang Belanja (Shopping Cart)\
    3.6 Wishlist\
    3.7 Chat (Komunikasi Pembeli dan Penjual)\
    3.8 Profil Penjual\
    3.9 Transaksi\
    3.10 Pembayaran (Payment)\
    3.11 Penilaian dan Ulasan (Rating & Review)\
    3.12 Profil Pengguna (User Profile)\
    3.13 Login (Single Sign-On/SSO)\
    3.14 Fitur Pendukung dan Sistem Navigasi\
    3.15 Footer Website\
    3.16 FAQ (Frequently Asked Questions)\
    3.17 Pembatalan Pesanan\
    3.18 Notifikasi\
    3.19 Rekomendasi Barang Serupa\
4.  Rencana Revisi dan Pengembangan Wireframe\
    4.1 Daftar Pembagian Tugas Anggota\
    4.2 Rincian Revisi Setiap Fitur\
5.  Spesifikasi Teknis dan Implementasi\
    5.1 Teknologi dan Tech Stack\
    5.2 Basis Data\
    5.3 Interaktivitas Sistem\
    5.4 Responsive Design\
6.  Rencana Pengujian dan Kriteria Keberhasilan\
7.  Penutup

------------------------------------------------------------------------

# 1. PENDAHULUAN

## 1.1 Latar Belakang

Kebutuhan mahasiswa terhadap barang penunjang kegiatan perkuliahan
maupun kebutuhan sehari-hari terus beragam. Di lingkungan kampus,
terdapat mahasiswa yang ingin menjual barang yang sudah tidak digunakan,
sementara mahasiswa lainnya membutuhkan barang dengan harga yang lebih
terjangkau. Namun, proses jual beli antarmahasiswa masih sering
dilakukan melalui media sosial atau komunikasi pribadi sehingga
informasi produk, kondisi barang, dan proses transaksi belum
terorganisasi dalam satu platform.

Berdasarkan kebutuhan tersebut, dikembangkan Operin sebagai platform
jual beli barang yang ditujukan khusus bagi mahasiswa Universitas
Indonesia. Operin menjadi wadah bagi mahasiswa untuk menawarkan,
mencari, dan membeli barang secara lebih praktis melalui satu website.

Pengembangan Operin tidak hanya berfokus pada penyediaan fitur jual
beli, tetapi juga memperhatikan kemudahan navigasi, komunikasi antara
pembeli dan penjual, keamanan akun, serta pengelolaan transaksi. Oleh
karena itu, diperlukan penyempurnaan rancangan antarmuka (mockup dan
wireframe) serta pengembangan sistem yang interaktif dan responsif agar
dapat digunakan melalui perangkat desktop maupun mobile.

## 1.2 Tujuan Pengembangan

Pengembangan website Operin bertujuan untuk:

1.  Menyediakan platform jual beli barang khusus bagi mahasiswa
    Universitas Indonesia.\
2.  Mempermudah mahasiswa dalam menjual dan menemukan barang yang
    dibutuhkan.\
3.  Menyediakan sistem pencarian, penyaringan, dan rekomendasi produk.\
4.  Memfasilitasi komunikasi antara pembeli dan penjual melalui fitur
    Chat.\
5.  Mempermudah pengguna dalam mengelola keranjang, pesanan, pembayaran,
    dan riwayat transaksi.\
6.  Meningkatkan kepercayaan pengguna melalui sistem verifikasi akun,
    penilaian, ulasan, serta fitur pelaporan.\
7.  Menghadirkan website yang interaktif dan responsif pada berbagai
    ukuran layar.

## 1.3 Sasaran Pengguna

Sasaran utama website Operin adalah mahasiswa Universitas Indonesia yang
ingin menjual maupun membeli barang dari sesama mahasiswa. Penggunaan
sistem login melalui Single Sign-On (SSO) UI dirancang untuk mendukung
pembatasan akses sesuai sasaran pengguna tersebut.

# 2. GAMBARAN UMUM PRODUK

## 2.1 Deskripsi Operin

Operin merupakan platform marketplace berbasis website yang
mempertemukan mahasiswa Universitas Indonesia sebagai penjual dan
pembeli. Platform ini menyediakan fasilitas untuk mengunggah produk,
mencari barang, berkomunikasi, melakukan transaksi, serta memberikan
penilaian setelah transaksi selesai.

Produk yang ditawarkan dapat berupa barang kebutuhan sehari-hari,
perlengkapan kuliah, elektronik, fashion, perabot, dan berbagai kategori
lainnya.

## 2.2 Konsep dan Alur Penggunaan

Secara umum, pengguna dapat mengakses Operin melalui tahapan berikut:

1.  Pengguna masuk ke website melalui halaman Login menggunakan SSO UI.\
2.  Pengguna diarahkan ke halaman Beranda untuk melihat produk dan
    rekomendasi.\
3.  Pengguna dapat mencari barang melalui menu Jelajah atau memilih
    kategori produk.\
4.  Pengguna membuka Detail Produk untuk melihat informasi barang dan
    penjual.\
5.  Pengguna dapat menghubungi penjual melalui Chat, menyimpan barang ke
    Wishlist, memasukkannya ke Keranjang, atau memilih Beli Sekarang.\
6.  Pengguna melanjutkan proses pembelian melalui Checkout dan memilih
    metode pembayaran QRIS atau COD.\
7.  Pengguna memantau perkembangan pesanan melalui menu Transaksi.\
8.  Setelah transaksi selesai, pembeli dapat memberikan rating dan
    ulasan kepada penjual.

Selain sebagai pembeli, pengguna juga dapat berperan sebagai penjual
dengan mengunggah barang melalui fitur Jual Barang.

## 2.3 Teknologi yang Digunakan

Pengembangan Operin direncanakan menggunakan teknologi berikut:

-   **Python:** bahasa pemrograman utama untuk pengembangan sisi
    server.\
-   **Flask:** framework Python untuk mengatur proses backend dan
    menghubungkan halaman website dengan basis data.\
-   **SQLite:** sistem basis data untuk menyimpan informasi pengguna,
    produk, keranjang, pesan, notifikasi, dan transaksi.\
-   **HTML, CSS, dan JavaScript:** digunakan untuk membangun tampilan
    website serta mengatur interaksi antarelemen.

# 3. RANCANGAN DAN SPESIFIKASI FITUR

## 3.1 Beranda (Homepage)

Beranda merupakan halaman utama yang pertama kali ditampilkan ketika
pengguna membuka website Operin. Halaman ini berfungsi sebagai pusat
informasi dan tempat pengguna menemukan barang yang tersedia.

Komponen Beranda meliputi:

**a. Hero Section**

Menampilkan identitas Operin melalui tulisan "Jual Beli Barang Khusus
Mahasiswa UI" disertai penjelasan singkat mengenai konsep platform.
Tersedia tombol Cari Sekarang yang mengarahkan pengguna ke halaman
Jelajah.

**b. Rekomendasi Untukmu (AI Recommend)**

Menampilkan produk berdasarkan aktivitas dan ketertarikan pengguna.
Sistem mempertimbangkan produk yang pernah dilihat, produk yang disimpan
ke Wishlist, kategori yang sering dipilih, kata kunci pencarian, serta
penjual yang produknya pernah dilihat.

Setiap aktivitas diberikan bobot tertentu untuk menghasilkan skor
ketertarikan. Produk dengan skor tertinggi diprioritaskan untuk
ditampilkan sebagai rekomendasi.

**c. Kategori Pilihan**

Menampilkan kategori produk berupa ikon, yaitu Perabot, Elektronik,
Dapur & Kebersihan, Fashion, Kecantikan, Buku & Alat Kuliah, serta
Olahraga & Hobi. Pengguna dapat memilih kategori tertentu atau Semua
untuk melihat seluruh produk.

**d. Daftar Semua Produk**

Menampilkan kartu produk yang memuat foto, nama barang, harga, jenis
transaksi, kondisi barang, dan lokasi COD. Kartu dapat dipilih untuk
membuka halaman Detail Produk.

**e. Navigasi Utama**

Menu navigasi terdiri atas Beranda, Jelajah, Jual Barang, Chat, dan
Transaksi. Tersedia pula akses menuju Keranjang, Notifikasi, dan Profil.

## 3.2 Jelajah Barang (Product Exploration)

Fitur Jelajah digunakan untuk mencari dan menemukan produk berdasarkan
kebutuhan pengguna.

Komponen fitur meliputi:

**a. Kolom Pencarian**

Digunakan untuk mencari barang berdasarkan nama atau informasi produk.

**b. Autocomplete dan Rekomendasi Pencarian**

Menampilkan saran produk yang sesuai ketika pengguna mulai mengetikkan
kata kunci.

**c. Filter Pencarian**

Pengguna dapat menyaring produk berdasarkan kategori, rentang harga,
kondisi barang, masa pemakaian, serta lokasi COD atau fakultas.

**d. Pengurutan Produk (Sorting)**

Menyediakan pilihan pengurutan berdasarkan Terbaru, Harga Terendah, dan
Harga Tertinggi.

**e. Reset Filter**

Mengembalikan kata kunci, kategori, lokasi, kondisi, masa pemakaian,
rentang harga, dan pengurutan ke pengaturan awal.

**f. Informasi Jumlah Produk**

Menampilkan jumlah produk yang ditemukan berdasarkan pencarian dan
filter yang digunakan.

**g. Empty State**

Menampilkan pemberitahuan apabila produk yang dicari tidak tersedia.
Pada kondisi ini, tersedia pilihan untuk mengaktifkan notifikasi dan
membuat permintaan barang. Kedua pilihan tersebut pada rancangan
implementasi awal masih berupa simulasi.

## 3.3 Detail Produk (Product Detail)

Halaman Detail Produk menampilkan informasi lengkap mengenai barang yang
dipilih pengguna.

Komponen yang tersedia meliputi:

1.  Foto produk berupa gambar utama dan thumbnail foto tambahan.\
2.  Nama dan harga barang.\
3.  Kategori dan kondisi barang.\
4.  Lokasi COD.\
5.  Deskripsi produk.\
6.  Informasi penjual, meliputi nama, foto atau inisial profil, rating,
    dan status verifikasi.\
7.  Tombol Chat untuk menghubungi penjual.\
8.  Tombol Tambah ke Keranjang.\
9.  Tombol Wishlist untuk menyimpan produk.\
10. Tombol Beli Sekarang untuk langsung melanjutkan pembelian tanpa
    memasukkan produk ke keranjang.

**Alur pembelian:**

1.  Pembeli membuka Detail Produk melalui Beranda, Jelajah, atau
    Keranjang.\
2.  Pembeli memilih Tambah ke Keranjang, Beli Sekarang, atau Chat.\
3.  Jika memilih Tambah ke Keranjang, produk masuk ke keranjang dan
    indikator jumlah barang diperbarui.\
4.  Jika memilih Beli Sekarang, pembeli langsung diarahkan ke proses
    Checkout.\
5.  Pada Keranjang, pembeli memilih barang yang akan dibeli dan menekan
    Checkout.\
6.  Pembeli memeriksa barang serta menentukan metode pembayaran.\
7.  Jika memilih QRIS, pembeli membuat pesanan, melakukan pemindaian
    kode QR, kemudian mengonfirmasi pembayaran.\
8.  Jika memilih COD, pembeli menghubungi penjual untuk menyepakati
    lokasi dan waktu pertemuan.\
9.  Pembeli memantau perkembangan pesanan melalui menu Transaksi.\
10. Setelah transaksi selesai, pembeli dapat memberikan ulasan.

## 3.4 Jual Barang (Sell Product)

Fitur Jual Barang memungkinkan mahasiswa menawarkan barang miliknya
kepada mahasiswa lain. Proses pemasangan produk dibagi menjadi tiga
tahap.

**a. Tahap 1: Informasi Barang**

Penjual mengisi informasi dasar berupa foto barang maksimal lima foto,
judul barang, kategori, dan kondisi barang.

**b. Tahap 2: Detail dan Harga**

Penjual melengkapi deskripsi produk, harga jual, serta informasi
pendukung lainnya.

**c. Tahap 3: Preview Produk**

Sistem menampilkan pratinjau produk dalam bentuk kartu menyerupai
tampilan pada halaman Beranda atau Jelajah. Penjual dapat memeriksa
kembali foto, nama, harga, kondisi, dan informasi lainnya sebelum
memublikasikan produk.

## 3.5 Keranjang Belanja (Shopping Cart)

Fitur Keranjang digunakan untuk menyimpan barang yang ingin dibeli
sebelum melanjutkan ke proses pembayaran.

Komponen fitur meliputi:

1.  **Daftar Barang:** menampilkan gambar, nama, kategori atau kondisi,
    lokasi, dan harga produk.\
2.  **Informasi Harga:** menampilkan harga masing-masing barang.\
3.  **Hapus Barang:** memungkinkan pengguna menghapus produk yang tidak
    jadi dibeli.\
4.  **Ringkasan Belanja:** menampilkan subtotal, biaya tambahan apabila
    ada, dan total pembayaran.\
5.  **Checkout:** mengarahkan pengguna ke proses transaksi dan
    pembayaran.

## 3.6 Wishlist

Wishlist merupakan fitur untuk menyimpan produk yang disukai atau ingin
dibeli di kemudian hari.

Komponen fitur meliputi:

1.  **Daftar Produk Favorit:** menampilkan nama, harga, kondisi,
    kategori, dan lokasi produk.\
2.  **Hapus dari Wishlist:** menghapus produk dari daftar favorit.\
3.  **Tombol Detail:** membuka halaman Detail Produk.\
4.  **Jumlah Produk Tersimpan:** menampilkan jumlah produk yang telah
    disimpan.

Wishlist berbeda dengan Keranjang. Keranjang digunakan untuk
mengumpulkan barang yang akan dibeli, sedangkan Wishlist digunakan untuk
menyimpan barang yang masih dipertimbangkan.

## 3.7 Chat (Komunikasi Pembeli dan Penjual)

Fitur Chat memfasilitasi komunikasi langsung antara pembeli dan penjual
sebelum maupun selama transaksi.

Komponen fitur meliputi:

1.  **Daftar Percakapan:** menampilkan nama pengguna, foto atau inisial
    profil, serta cuplikan pesan terakhir.\
2.  **Pencarian Percakapan:** mencari percakapan berdasarkan nama
    pengguna.\
3.  **Filter Percakapan:** mengelompokkan daftar percakapan berdasarkan
    kategori yang tersedia.\
4.  **Ruang Percakapan:** menampilkan pesan masuk dan keluar beserta
    waktu pengiriman.\
5.  **Kolom Pengiriman Pesan:** memungkinkan pengguna mengetik dan
    mengirim pesan.\
6.  **Informasi Profil Lawan Bicara:** menampilkan identitas, status,
    dan tombol Lihat Profil.\
7.  **Informasi Produk yang Dibicarakan:** menampilkan gambar, nama,
    harga, dan kondisi produk.\
8.  **Profil Penjual dari Chat:** menyediakan akses menuju halaman
    Profil Penjual.

## 3.8 Profil Penjual

Profil Penjual merupakan halaman yang memberikan informasi mengenai
pengguna yang menawarkan barang di Operin.

Informasi yang ditampilkan meliputi:

1.  Identitas penjual berupa nama, foto atau inisial profil, dan status
    verifikasi.\
2.  Informasi keanggotaan pengguna.\
3.  Statistik penjual berupa total barang yang dijual, rating, dan
    jumlah transaksi.\
4.  Daftar barang yang sedang dipasarkan.\
5.  Tombol Chat Penjual.\
6.  Tombol Kembali ke Chat untuk melanjutkan percakapan sebelumnya.

## 3.9 Transaksi

Fitur Transaksi digunakan untuk mengelola dan memantau aktivitas
pembelian pengguna.

**a. Daftar Riwayat Transaksi**

Menampilkan nama produk, tanggal transaksi, harga, dan status pesanan.

**b. Kategori Status Transaksi**

Status transaksi dibagi menjadi empat kategori:

-   **Menunggu Pembayaran:** pesanan telah dibuat, tetapi pembayaran
    belum diselesaikan.\
-   **Diproses:** pembayaran atau pesanan telah diproses dan barang
    sedang dipersiapkan penjual.\
-   **Selesai:** transaksi berhasil diselesaikan.\
-   **Dibatalkan:** transaksi tidak dilanjutkan atau telah dibatalkan.

**c. Informasi Tanggal dan Harga**

Menampilkan tanggal transaksi dan nominal pembayaran.

**d. Detail Transaksi**

Menampilkan nama produk, harga, tanggal transaksi, total pembayaran,
metode pembayaran, status transaksi, dan perkembangan pesanan.

**e. Tombol Aksi Berdasarkan Status**

Tombol tindakan menyesuaikan status pesanan, yaitu Bayar Sekarang pada
status Menunggu Pembayaran, Hubungi Penjual pada status Diproses, serta
Beri Ulasan pada status Selesai.

## 3.10 Pembayaran (Payment)

Fitur Pembayaran digunakan untuk menyelesaikan transaksi pembelian.

Metode pembayaran yang direncanakan meliputi:

**a. QRIS**

Pengguna dapat memilih pembayaran digital melalui QRIS. Sistem
menampilkan kode QR yang digunakan untuk melakukan pembayaran.

**b. COD (Cash on Delivery)**

Pembeli melakukan pembayaran secara langsung ketika bertemu dengan
penjual di lokasi yang telah disepakati.

**c. Ringkasan Pembayaran**

Menampilkan total nominal yang harus dibayarkan.

**d. Konfirmasi Pembayaran**

Pengguna dapat melanjutkan proses melalui tombol pembayaran. Pada
implementasi awal, pembayaran QRIS masih berupa simulasi dan belum
terintegrasi dengan penyedia pembayaran maupun sistem verifikasi QRIS
secara nyata.

## 3.11 Penilaian dan Ulasan (Rating & Review)

Fitur ini memungkinkan pembeli memberikan penilaian setelah transaksi
selesai.

Komponen fitur meliputi:

1.  **Informasi Produk yang Dinilai:** menampilkan nama produk yang
    telah dibeli.\
2.  **Rating Bintang:** pengguna dapat memberikan penilaian menggunakan
    skala satu sampai lima bintang.\
3.  **Kolom Ulasan:** menyediakan ruang untuk menuliskan pengalaman atau
    pendapat.\
4.  **Kirim Ulasan:** mengirimkan rating dan komentar kepada sistem.

Fitur ini diharapkan membantu membangun kepercayaan antarpengguna dan
memberikan gambaran mengenai reputasi penjual.

## 3.12 Profil Pengguna (User Profile)

Halaman Profil digunakan untuk mengelola informasi pribadi dan aktivitas
pengguna.

**a. Informasi Profil Utama**

Menampilkan foto atau inisial profil, nama lengkap, status keanggotaan,
jumlah barang yang dijual, jumlah barang terjual, dan rating penjual.

**b. Akun dan Keamanan**

Menampilkan nama lengkap, NPM, fakultas atau jurusan, bio, status
verifikasi akun, email UI, nomor HP, dan status verifikasi KTP. Tersedia
tombol Edit Profil dan Ganti Password. Fitur perubahan password pada
implementasi awal masih berupa pemberitahuan bahwa fitur akan tersedia.

**c. Pesanan Saya**

Menampilkan daftar pesanan beserta nama produk, harga, tanggal
pembelian, dan status transaksi. Pengguna dapat memilih tombol Bayar
atau Detail.

**d. Barang Saya**

Menampilkan produk yang dipasarkan oleh pengguna. Tersedia tindakan
Lihat, Edit, dan Hapus. Pada implementasi awal, fungsi Edit dan Hapus
masih berupa simulasi pemberitahuan.

**e. Wishlist dan Keranjang**

Memberikan akses menuju daftar produk favorit dan barang yang telah
dimasukkan ke keranjang.

**f. Pengaturan**

Menyediakan pengaturan notifikasi chat, privasi profil, tampilan nomor
HP, serta pilihan metode pembayaran QRIS/E-Wallet dan COD. Pengaturan
tertentu menggunakan tombol toggle.

**g. Edit Profil**

Memungkinkan pengguna mengubah nama dan bio melalui formulir. Setelah
perubahan disimpan, informasi profil dan inisial avatar menyesuaikan
data terbaru.

**h. Logout**

Mengakhiri sesi penggunaan akun melalui konfirmasi sebelum pengguna
diarahkan kembali ke halaman Login.

## 3.13 Login (Single Sign-On/SSO)

Fitur Login dirancang menggunakan sistem Single Sign-On Universitas
Indonesia.

Komponen fitur meliputi:

1.  **Login melalui SSO UI:** menyediakan akses masuk menggunakan akun
    Universitas Indonesia.\
2.  **Verifikasi Identitas Pengguna:** memastikan akun yang digunakan
    merupakan bagian dari sivitas akademika UI sesuai ketentuan akses
    Operin.\
3.  **Akses ke Akun Operin:** mengarahkan pengguna ke halaman utama
    setelah autentikasi berhasil.\
4.  **Integrasi Akun Universitas Indonesia:** memungkinkan pengguna
    menggunakan satu akun universitas tanpa membuat akun baru khusus
    Operin.

## 3.14 Fitur Pendukung dan Sistem Navigasi

Fitur pendukung dirancang untuk meningkatkan kemudahan penggunaan
website.

**a. Jumlah Keranjang dan Jumlah Notifikasi**

Menampilkan indikator jumlah barang dalam keranjang serta jumlah
notifikasi yang belum dibaca.

**b. Navigasi Antarhalaman**

Memungkinkan pengguna berpindah halaman melalui menu utama, tombol
kembali, dan tombol tindakan.

**c. Responsive Design**

Tampilan website menyesuaikan ukuran layar laptop, tablet, dan
smartphone. Pada layar kecil, susunan menu, formulir, dan keranjang akan
menyesuaikan agar tetap mudah digunakan.

**d. Empty State**

Menampilkan informasi ketika belum terdapat data, seperti Wishlist
kosong, Keranjang kosong, atau produk tidak tersedia.

## 3.15 Footer Website

Footer merupakan bagian paling bawah halaman website yang menyediakan
identitas platform dan navigasi tambahan.

Komponen footer meliputi:

1.  **Identitas Operin:** menampilkan nama platform dan keterangan
    singkat mengenai layanan jual beli untuk mahasiswa UI.\
2.  **Informasi Hak Cipta:** menampilkan tulisan "©️ 2026 Operin. Semua
    hak dilindungi."\
3.  **FAQ/Pusat Bantuan:** menyediakan tautan menuju halaman FAQ.

## 3.16 FAQ (Frequently Asked Questions)

FAQ merupakan halaman pusat bantuan yang berisi pertanyaan umum beserta
jawabannya.

Kategori pertanyaan meliputi:

1.  **Akun dan Keanggotaan:** informasi mengenai pengguna yang dapat
    mengakses Operin, proses login, dan pengubahan profil.\
2.  **Pembelian Barang:** panduan mencari barang, menggunakan Wishlist,
    melakukan pembelian, serta memilih QRIS atau COD.\
3.  **Penjualan Barang:** panduan mengunggah produk, mengisi informasi
    barang, dan berkomunikasi dengan calon pembeli.\
4.  **Transaksi dan Keamanan:** informasi status transaksi, pemberian
    ulasan, dan penanganan ketidaksesuaian barang.

FAQ menggunakan tampilan accordion sehingga pengguna dapat membuka dan
menutup jawaban dengan mengeklik pertanyaan. Tersedia pula tombol
Kembali ke Beranda.

## 3.17 Pembatalan Pesanan

Fitur Pembatalan Pesanan memungkinkan pengguna membatalkan pesanan
dengan status Menunggu Pembayaran.

Komponen fitur meliputi:

1.  **Tombol Batalkan Pesanan:** tersedia pada daftar transaksi dan
    halaman Detail Transaksi.\
2.  **Konfirmasi Pembatalan:** menampilkan ringkasan pesanan dan
    pemberitahuan bahwa pembatalan tidak dapat dikembalikan.\
3.  **Pemilihan Alasan Pembatalan:** menyediakan pilihan Berubah
    pikiran, Salah pilih metode bayar, Ingin ganti barang, dan Lainnya.\
4.  **Tombol Konfirmasi dan Kembali:** pengguna dapat membatalkan proses
    atau melanjutkan pembatalan.\
5.  **Notifikasi Keberhasilan:** menampilkan pemberitahuan bahwa pesanan
    berhasil dibatalkan.\
6.  **Tab Transaksi Dibatalkan:** memindahkan pesanan yang dibatalkan ke
    kategori Dibatalkan.\
7.  **Detail Riwayat Pembatalan:** menampilkan tanggal dan waktu
    pembatalan, alasan, serta ID pesanan.\
8.  **Tombol Kembali:** mengarahkan pengguna ke daftar transaksi.

## 3.18 Notifikasi

Fitur Notifikasi digunakan untuk memberikan informasi mengenai aktivitas
yang terjadi pada akun pengguna.

**a. Ikon Lonceng**

Ikon lonceng menggantikan ikon Wishlist pada navbar desktop dan bar atas
mobile. Badge berwarna kuning menunjukkan jumlah notifikasi yang belum
dibaca.

**b. Tab Filter**

Pengguna dapat menyaring notifikasi berdasarkan kategori Semua, Chat,
Transaksi, dan Info. Setiap kategori menampilkan jumlah notifikasi yang
tersedia.

**c. Tandai Semua Dibaca**

Menyediakan tindakan untuk mengubah seluruh notifikasi menjadi sudah
dibaca.

**d. Kartu Notifikasi**

Setiap kartu menampilkan foto barang, judul informasi, ringkasan,
kategori, dan waktu. Penanda visual membedakan notifikasi yang belum
dibaca. Ketika dipilih, kartu akan mengarahkan pengguna ke halaman
terkait, seperti Chat, Detail Transaksi, atau Bantuan.

**e. Dropdown Pratinjau**

Pada desktop, pengguna dapat melihat lima notifikasi terbaru melalui
dropdown serta memilih tautan Lihat Semua Notifikasi. Pada mobile, ikon
lonceng langsung mengarahkan pengguna ke halaman Notifikasi.

**f. Kondisi Kosong**

Apabila belum terdapat notifikasi, sistem menampilkan pesan penjelasan
dan tombol Jelajahi Barang.

Jenis notifikasi yang tersedia meliputi:

-   **Chat:** pesan baru dari pembeli atau penjual, termasuk kesepakatan
    COD.\
-   **Transaksi:** perubahan status Menunggu Pembayaran, Diproses,
    Selesai, dan Dibatalkan.\
-   **Info:** informasi verifikasi akun dan panduan keamanan COD.

Perubahan rancangan dilakukan dengan mengganti ikon hati pada navigasi
menjadi ikon lonceng. Namun, penggunaan ikon hati pada kartu produk
untuk menyimpan Wishlist tetap perlu disepakati oleh kelompok.

## 3.19 Rekomendasi Barang Serupa

Fitur Rekomendasi Barang Serupa menampilkan produk lain yang memiliki
kemiripan dengan barang yang sedang dilihat. Fitur ini ditempatkan pada
bagian bawah halaman Detail Produk.

Komponen fitur meliputi:

1.  **Menampilkan Produk Serupa:** merekomendasikan produk berdasarkan
    kategori, jenis barang, atau karakteristik yang serupa.\
2.  **Informasi Produk Rekomendasi:** menampilkan nama, harga, kondisi,
    dan informasi penjual.\
3.  **Akses ke Detail Produk:** memungkinkan pengguna membuka halaman
    detail produk yang direkomendasikan.\
4.  **Menemukan Alternatif Barang:** membantu pengguna menemukan pilihan
    lain tanpa harus kembali ke halaman Jelajah.

# 4. RENCANA REVISI DAN PENGEMBANGAN WIREFRAME

Revisi mockup dan wireframe dilakukan berdasarkan pembagian tugas
anggota kelompok. Setiap anggota bertanggung jawab memperbaiki rancangan
fitur sesuai kebutuhan dan hasil kesepakatan kelompok.

## 4.1 Daftar Pembagian Tugas Anggota

  No.   Nama Anggota   Bagian yang Dikerjakan
  ----- -------------- ------------------------
  1     Cia            Notifikasi
  2     Manda          Beranda dan Jelajah
  3     Jemima         Jual Barang
  4     Fairuz         Chat
  5     Nisa           Detail Produk
  6     Mute           Bantuan dan Keamanan
  7     Naufal         Login
  8     Winara         Tampilan Visual
  9     Keyzi          FAQ
  10    Bintang        Transaksi
  11    Adzkia         Belum ditentukan

## 4.2 Rincian Revisi Setiap Fitur

**1. Cia -- Notifikasi**

-   Mengganti akses Wishlist pada navigasi menjadi Notifikasi.\
-   Membuat atau merevisi wireframe halaman Notifikasi.\
-   Menyesuaikan akses Notifikasi dari halaman utama.

**2. Manda -- Beranda dan Jelajah**

-   Membuat atau merevisi wireframe Beranda dan Jelajah.\
-   Menyesuaikan elemen navigasi utama.\
-   Memperbaiki tampilan pencarian, kategori, dan kartu produk.

**3. Jemima -- Jual Barang**

-   Membuat atau merevisi wireframe fitur Jual Barang.\
-   Menambahkan bagian unggah foto, informasi barang, harga, kategori,
    dan publikasi produk.

**4. Fairuz -- Chat**

-   Membuat atau merevisi wireframe fitur Chat.\
-   Menampilkan daftar percakapan.\
-   Membuat tampilan ruang percakapan antara pembeli dan penjual.

**5. Nisa -- Detail Produk**

-   Menambahkan tombol Beli Sekarang pada halaman Detail Produk.\
-   Menyesuaikan alur dari Detail Produk menuju proses pembelian.

**6. Mute -- Bantuan dan Keamanan**

-   Membuat atau merevisi fitur Bantuan dan Keamanan.\
-   Menambahkan fitur Report/Laporkan untuk menangani masalah atau
    aktivitas mencurigakan.

**7. Naufal -- Login**

-   Menyesuaikan halaman Login menggunakan SSO UI.\
-   Menggunakan logo final Operin berupa ilustrasi biawak pada tampilan
    Login.

**8. Winara -- Tampilan Visual**

-   Menerapkan palet warna hijau, kuning, dan biru tua secara
    konsisten.\
-   Menghapus bagian Promo & Diskon serta Metode Pembayaran yang sudah
    tidak digunakan.

**9. Keyzi -- FAQ**

-   Menambahkan FAQ pada bagian Footer.\
-   Membuat wireframe atau tampilan halaman FAQ agar pengguna dapat
    mengakses informasi pertanyaan umum.

**10. Bintang -- Transaksi**

-   Menambahkan opsi Batalkan Pesanan pada transaksi dengan status
    Menunggu Pembayaran.\
-   Menyesuaikan wireframe halaman Transaksi agar alur pembatalan
    terlihat jelas.

**11. Adzkia -- Wishlist**

-   Menyimpan barang yang disukai pengguna ke dalam daftar wishlist.
-   Memudahkan pengguna menemukan kembali barang yang ingin dibeli tanpa perlu mencarinya dari awal.

# 5. SPESIFIKASI TEKNIS DAN IMPLEMENTASI

## 5.1 Teknologi dan Tech Stack

Pengembangan website Operin menggunakan teknologi berikut:

  Teknologi    Fungsi
  ------------ ------------------------------------------------------------
  Python       Bahasa pemrograman backend
  Flask        Framework untuk mengembangkan backend dan mengatur routing
  SQLite       Basis data untuk menyimpan informasi sistem
  HTML         Membentuk struktur halaman website
  CSS          Mengatur desain dan tata letak
  JavaScript   Mengatur interaksi dan perilaku elemen website

## 5.2 Basis Data

SQLite digunakan sebagai sistem basis data untuk menyimpan dan mengelola
informasi yang dibutuhkan Operin.

Data yang direncanakan untuk dikelola meliputi:

1.  Data pengguna dan profil.\
2.  Data produk dan kategori.\
3.  Data foto produk.\
4.  Data keranjang belanja.\
5.  Data Wishlist.\
6.  Data percakapan dan pesan.\
7.  Data transaksi dan pembayaran.\
8.  Data rating dan ulasan.\
9.  Data notifikasi.\
10. Data pembatalan pesanan.

## 5.3 Interaktivitas Sistem

Website Operin dirancang agar elemen antarmuka tidak hanya bersifat
visual, tetapi juga dapat digunakan secara interaktif.

Interaksi yang direncanakan mencakup:

-   Navigasi ant halaman.\
-   Pencarian dan penyaringan produk.\
-   Pengurutan produk.\
-   Penambahan dan penghapusan barang dari Keranjang serta Wishlist.\
-   Pengunggahan produk.\
-   Pengiriman pesan melalui Chat.\
-   Proses Checkout dan pemilihan metode pembayaran.\
-   Perubahan status transaksi.\
-   Pembatalan pesanan.\
-   Pengiriman rating dan ulasan.\
-   Pengelolaan notifikasi.\
-   Pengubahan informasi profil.

Fitur yang belum terhubung dengan layanan eksternal, seperti verifikasi
QRIS dan integrasi SSO UI, perlu dibedakan dari fitur yang sudah dapat
dijalankan pada implementasi awal.

## 5.4 Responsive Design

Website Operin menggunakan konsep responsive design atau tampilan dua
perangkat (2-in-1). Tampilan akan menyesuaikan ukuran layar secara
otomatis.

**a. Tampilan Desktop**

Pada layar yang lebih lebar, website menampilkan navigasi utama secara
horizontal, susunan kartu produk dalam beberapa kolom, serta panel
informasi yang dapat ditampilkan berdampingan.

**b. Tampilan Mobile**

Pada layar yang lebih kecil, tata letak menyesuaikan lebar perangkat.
Kartu produk, formulir, dan informasi transaksi disusun agar tetap mudah
dibaca. Elemen navigasi juga disesuaikan agar pengguna dapat mengakses
fitur dengan nyaman.

Dengan rancangan ini, pengguna dapat menggunakan Operin melalui laptop,
tablet, maupun smartphone tanpa kehilangan fungsi utama website.

# 6. RENCANA PENGUJIAN DAN KRITERIA KEBERHASILAN

Pengujian dilakukan untuk memastikan bahwa fitur yang dikembangkan dapat
berjalan sesuai kebutuhan pengguna.

Beberapa aspek yang perlu diuji meliputi:

1.  **Pengujian Navigasi:** memastikan seluruh menu dan tombol
    mengarahkan pengguna ke halaman yang sesuai.\
2.  **Pengujian Produk:** memastikan pencarian, filter, sorting, Detail
    Produk, dan rekomendasi berjalan dengan benar.\
3.  **Pengujian Penjualan:** memastikan formulir Jual Barang dapat
    menerima informasi produk dan menampilkan pratinjau.\
4.  **Pengujian Keranjang dan Wishlist:** memastikan produk dapat
    ditambahkan, ditampilkan, dan dihapus.\
5.  **Pengujian Chat:** memastikan pengguna dapat membuka percakapan dan
    mengirim pesan.\
6.  **Pengujian Transaksi:** memastikan proses Checkout, perubahan
    status, dan pembatalan pesanan berjalan sesuai alur.\
7.  **Pengujian Notifikasi:** memastikan notifikasi dapat ditampilkan
    berdasarkan kategori dan status keterbacaan.\
8.  **Pengujian Profil:** memastikan informasi pengguna dapat
    ditampilkan dan diperbarui.\
9.  **Pengujian Responsive Design:** memastikan tampilan dapat
    menyesuaikan ukuran layar desktop dan mobile.\
10. **Pengujian Integrasi Basis Data:** memastikan data yang dimasukkan
    dapat disimpan dan ditampilkan kembali dengan benar.

Website dinyatakan memenuhi kebutuhan awal apabila fitur utama dapat
digunakan sesuai alur yang direncanakan, data dapat dikelola melalui
SQLite, serta tampilan dapat menyesuaikan perangkat yang digunakan.

# 7. PENUTUP

Proposal pengembangan website Operin disusun sebagai pedoman dalam
proses penyempurnaan rancangan antarmuka dan pengembangan sistem
marketplace khusus mahasiswa Universitas Indonesia. Melalui berbagai
fitur yang direncanakan, Operin diharapkan dapat mempermudah mahasiswa
dalam melakukan aktivitas jual beli barang, mulai dari pencarian produk,
komunikasi dengan penjual, hingga pengelolaan transaksi.

Pengembangan dilakukan dengan memperhatikan kebutuhan pengguna,
konsistensi tampilan visual, interaktivitas sistem, serta responsivitas
website pada perangkat desktop dan mobile. Dengan adanya pembagian tugas
yang jelas dan penggunaan teknologi Python, Flask, serta SQLite, proses
pengembangan diharapkan dapat berjalan lebih terarah dan menghasilkan
website yang sesuai dengan tujuan awal perancangan Operin.


---

# 8. SPESIFIKASI VISUAL DAN DESIGN SYSTEM

Bagian ini menjadi acuan visual utama dalam pengembangan website Operin. Seluruh tampilan harus mengikuti file `index 3.html` yang diberikan sebagai referensi mockup. AI atau pengembang tidak diperbolehkan mengganti identitas visual, membuat palet warna baru, atau mengubah struktur halaman tanpa alasan dan persetujuan.

## 8.1 Referensi Desain Utama

- **File acuan:** `index 3.html`.
- **Produk:** Operin – platform jual beli barang antarmahasiswa Universitas Indonesia.
- **Karakter desain:** modern, ramah, sederhana, bersih, mudah dipahami, dan berorientasi pada aktivitas marketplace mahasiswa.
- **Prioritas:** kemiripan dengan mockup HTML, konsistensi antarhalaman, keterbacaan, dan kemudahan navigasi.
- **Jenis tampilan:** responsive website untuk desktop, tablet, dan smartphone.

## 8.2 Tipografi

| Penggunaan | Font | Ukuran/ketebalan acuan |
|---|---|---|
| Seluruh teks website | Inter, sans-serif | Font utama seluruh halaman |
| Judul utama/hero | Inter | 36 px, bold (700) pada hero beranda |
| Judul bagian | Inter | Umumnya 24 px, bold (700) |
| Judul kartu/komponen | Inter | 14–20 px, semibold/bold (600–700) |
| Isi/deskripsi | Inter | Umumnya 14–16 px, regular (400) |
| Label, metadata, keterangan | Inter | Umumnya 10–13 px, regular/medium (400–500) |
| Navigasi desktop | Inter | 14 px, medium (500); menu aktif bold (700) |
| Wordmark Operin | Inter | 22 px, extra bold (800) |

Gunakan Google Font **Inter** dengan variasi weight 300, 400, 500, 600, dan 700 sebagaimana referensi HTML. Jika font tidak dapat dimuat, gunakan fallback sans-serif. Jangan mengganti dengan Poppins, Roboto, Arial, atau font dekoratif lain.

## 8.3 Palet Warna

Warna berikut diambil dari CSS pada file mockup. Kode warna harus digunakan secara konsisten.

| Token | Kode warna | Fungsi |
|---|---|---|
| Background utama | `#FFF9E6` | Latar dasar halaman website (kuning muda) |
| Background putih | `#FFFFFF` | Kartu produk, panel, formulir, dropdown, dan bidang konten |
| Background abu-abu muda | `#F8FAFC` | Area foto produk, bidang sekunder, dan elemen netral |
| Abu-abu gelap muda | `#E2E8F0` | Area/permukaan abu-abu sekunder |
| Navy | `#14213D` | Navbar desktop dan elemen identitas gelap |
| Teks navbar | `#FFFFFF` | Teks dan ikon pada navbar |
| Hijau | `#2D6A4F` | Background hero section beranda |
| Biru | `#4A85F6` | Warna sekunder, tautan/aksi sekunder, dan aksen interaksi |
| Kuning | `#FBE94D` | Aksen kategori, label, dan tombol utama pada hero |
| Sand | `#F3CA8B` | Label kondisi barang dan aksen hangat |
| Magenta | `#D73266` | Warna primer tombol utama dan harga produk |
| Magenta hover | `#B92551` | Kondisi hover tombol primer |
| Teks utama | `#1F2937` | Judul, isi utama, dan teks umum |
| Teks sekunder | `#6B7280` | Deskripsi sekunder, metadata, dan placeholder |
| Border | `#E5E7EB` | Garis tepi kartu, input, dan pemisah |
| Kuning wordmark | `#FFD400` | Badge pada logo Operin |

**Aturan penggunaan warna:**
1. Background halaman utama menggunakan `#FFF9E6`, bukan putih polos atau warna gelap.
2. Navbar desktop menggunakan navy `#14213D` dengan teks putih.
3. Hero beranda menggunakan hijau `#2D6A4F`, teks putih, dan tombol kuning `#FBE94D`.
4. Tombol aksi primer umum menggunakan magenta `#D73266` dengan teks putih.
5. Biru `#4A85F6` digunakan sebagai warna sekunder, misalnya tombol terapkan filter dan indikator aktif tertentu.
6. Kartu dan panel konten umumnya menggunakan background putih, border `#E5E7EB`, dan sudut membulat.
7. Jangan menggunakan warna baru yang tidak tercantum, kecuali warna status yang memang dibutuhkan (contoh: merah untuk pembatalan/kesalahan) dan harus konsisten.

## 8.4 Bentuk Komponen dan Tata Letak

| Komponen | Ketentuan dari mockup |
|---|---|
| Lebar konten desktop | Maksimal sekitar 1.200 px dan berada di tengah halaman |
| Padding horizontal konten | Sekitar 20 px |
| Navbar | Full-width saat posisi awal; berubah menjadi bentuk pill/membulat saat halaman discroll |
| Radius kecil | 8 px |
| Radius sedang | 12 px |
| Radius besar | 16 px |
| Tombol pill | Radius sangat membulat/50 px atau 9999 px |
| Kartu produk | Background putih, border tipis, radius 12 px, foto produk di bagian atas |
| Input pencarian | Background putih, border abu-abu, bentuk pill |
| Panel/form | Background putih, border abu-abu, radius 12–16 px |
| Ikon | Gunakan Phosphor Icons sebagaimana HTML, bukan emoji sebagai pengganti ikon UI |
| Logo | Gunakan wordmark Operin dan maskot biawak dari HTML; jangan mengganti maskot |

## 8.5 Navigasi dan Responsivitas

**Desktop:**
- Navbar berisi logo Operin, menu Beranda, Jelajah, Jual Barang, Chat, dan Transaksi.
- Ikon akses cepat digunakan untuk Keranjang, Wishlist, Notifikasi, dan Profil sesuai susunan pada HTML.
- Lebar konten maksimal sekitar 1.200 px.
- Kartu produk ditampilkan dalam grid beberapa kolom.

**Mobile:**
- Navigasi utama berubah menjadi bottom navigation sebagaimana implementasi HTML.
- Bottom navigation menampilkan Beranda, Jelajah, Jual, dan Chat; akses fitur lain mengikuti tombol/ikon yang disediakan pada tampilan mobile.
- Susunan konten, form, kartu, dan panel harus menyesuaikan lebar layar tanpa horizontal overflow.
- Pada layar kecil, kolom berdampingan dapat disusun vertikal.

**Breakpoint yang terlihat pada CSS:**
- Tablet/layar menengah: `max-width: 992px`.
- Mobile: `max-width: 768px`.
- Desktop: `min-width: 769px` untuk menyembunyikan bottom navigation.

## 8.6 Gaya Tombol dan Status

- Tombol primer: magenta `#D73266`, teks putih, radius pill.
- Tombol sekunder/outline: background putih, border `#E5E7EB`, teks `#1F2937`, radius pill.
- Tombol hero: kuning `#FBE94D`, teks gelap, radius pill.
- Tombol terapkan filter: biru `#4A85F6`, teks putih.
- Label kategori: kuning `#FBE94D`.
- Label kondisi barang: sand `#F3CA8B`.
- Status barang terjual: merah muda/merah sebagaimana komponen status pada HTML.
- Status aktif navigasi: teks kuning dan latar navy transparan.
- Hover harus halus dan tidak mengubah identitas dasar komponen.

---

# 9. DAFTAR SCREENSHOT MOCKUP DAN PEMETAAN HALAMAN

**Dokumentasi visual:** Screenshot di bawah ini diambil langsung dari mockup interaktif `index 3.html` pada ukuran desktop 1440 px. Tujuh halaman prioritas juga dilengkapi screenshot mobile 390 px. Gambar disertakan sebagai file PNG dalam folder `operin_mockup_screenshots` yang berada satu folder dengan dokumen PRD. Tampilan yang belum tersedia sebagai halaman tersendiri (misalnya FAQ) tidak dibuat-buat.

Untuk setiap screenshot, tampilkan seluruh area halaman yang relevan, termasuk navbar jika halaman tersebut menggunakannya. Gunakan ukuran desktop 1440 px sebagai dokumentasi utama. Tambahkan screenshot mobile untuk halaman Beranda, Jelajah, Detail Produk, Jual Barang, Chat, Transaksi, dan Profil agar perilaku responsive juga terdokumentasi.

| No. | Nama screenshot yang disarankan | Halaman/komponen yang ditunjukkan | Bagian PRD yang dirujuk | Isi yang wajib terlihat |
|---|---|---|---|---|
| 1 | `01-login.png` | Login / SSO (`#page-login`) | 3.13 | Ilustrasi/identitas Operin, teks pengantar, tombol Masuk dengan SSO, opsi Buat Akun/Daftar & Masuk, dan keterangan persetujuan |
| 2 | `02-beranda.png` | Beranda (`#page-beranda`) | 3.1 | Navbar, hero hijau, tombol Cari Sekarang, rekomendasi AI, kategori pilihan, dan daftar produk |
| 3 | `03-jelajah.png` | Jelajah (`#page-jelajah`) | 3.2 | Judul Jelajah, kolom pencarian, saran pencarian, tombol/filter, sorting, jumlah hasil, dan grid produk/empty state |
| 4 | `04-detail-produk.png` | Detail Produk (`#page-detail-produk`) | 3.3 dan 3.19 | Galeri foto, nama dan harga produk, kondisi, lokasi COD, deskripsi, profil penjual, tombol Chat/Keranjang/Beli Sekarang, serta rekomendasi barang serupa jika tampil |
| 5 | `05-jual-barang.png` | Jual Barang (`#page-jual`) | 3.4 | Stepper tiga tahap, unggah foto, informasi barang, detail dan harga, serta preview produk |
| 6 | `06-chat.png` | Chat (`#page-chat`) | 3.7 | Daftar percakapan, pencarian/filter jika ada, ruang chat, informasi produk yang dibahas, dan kolom pesan |
| 7 | `07-transaksi.png` | Daftar Transaksi (`#page-transaksi`) | 3.9 dan 3.17 | Tab status transaksi, kartu/daftar pesanan, nominal, tanggal, dan tombol aksi sesuai status |
| 8 | `08-detail-transaksi.png` | Detail Transaksi (`#page-detail-transaksi`) | 3.9 dan 3.17 | Kartu status, informasi produk, rincian transaksi, rincian pembatalan jika relevan, tombol bayar/hubungi/batalkan |
| 9 | `09-pembayaran.png` | Pembayaran (`#page-pembayaran`) | 3.10 | Total tagihan, pilihan QRIS dan COD, instruksi pembayaran, serta tombol konfirmasi |
| 10 | `10-penilaian.png` | Beri Penilaian (`#page-penilaian`) | 3.11 | Produk yang dinilai, penjual, pilihan bintang, kolom ulasan, dan tombol kirim |
| 11 | `11-keranjang.png` | Keranjang Belanja (`#page-keranjang`) | 3.5 | Daftar produk, kontrol hapus/pilih jika tersedia, ringkasan belanja, total, dan tombol checkout |
| 12 | `12-wishlist.png` | Wishlist (`#page-wishlist`) | 3.6 | Daftar produk tersimpan, informasi produk, akses detail, dan aksi hapus dari wishlist |
| 13 | `13-profil-pengguna.png` | Profil Pengguna (`#page-profil`) | 3.12 | Identitas pengguna, status verifikasi, statistik, menu Akun & Keamanan, Pesanan Saya, Barang Saya, Wishlist & Keranjang, Pengaturan, dan Keluar |
| 14 | `14-profil-penjual.png` | Profil Penjual (`#page-profil-penjual`) | 3.8 | Identitas penjual, status verifikasi, statistik, tombol Chat Penjual/Kembali ke Chat, dan daftar barang yang dijual |
| 15 | `15-notifikasi.png` | Notifikasi (`#page-notifikasi`) | 3.18 | Judul Notifikasi, kartu notifikasi, kategori/jenis notifikasi, ringkasan pesan, waktu, dan status baca jika tersedia |
| 16 | `16-modal-edit-profil.png` | Modal Edit Profil (`#modal-edit-profile`) | 3.12.g | Form edit nama/bio dan tombol simpan/batal |
| 17 | `17-modal-batalkan-pesanan.png` | Modal Pembatalan Pesanan (`#modal-cancel-order`) | 3.17 | Konfirmasi pembatalan, alasan pembatalan, dan tombol kembali/konfirmasi |

### 9.1 Format Penempatan Screenshot dalam PRD

Gunakan pola berikut pada setiap subbab fitur:

**Gambar 3.x. Tampilan halaman [Nama Halaman]**

[![Contoh screenshot halaman Operin](operin_mockup_screenshots/beranda.png)](operin_mockup_screenshots/beranda.png)

*Gambar contoh. Seluruh screenshot per halaman tersedia pada subbagian 9.3.*

*Sumber: Mockup website Operin, file index 3.html.*

Setiap screenshot harus memiliki:
1. Nomor gambar yang berurutan.
2. Nama halaman yang jelas.
3. Keterangan singkat mengenai fungsi tampilan.
4. Rujukan ke subbab fitur yang menjelaskan halaman tersebut.

### 9.2 Keterangan Pengambilan Screenshot

Screenshot dibuat dengan membuka setiap state halaman pada mockup HTML, kemudian mengambil tampilan desktop (1440 px). Untuk halaman prioritas, pengambilan diulang pada viewport mobile (390 px). Modal Edit Profil dan Pembatalan Pesanan ditampilkan terpisah agar isi modal dapat dibaca.

### 9.3 Screenshot Aktual Mockup Operin

Berikut gambar aktual dari file `index 3.html`. Setiap gambar diberi nama sesuai halaman dan dapat digunakan sebagai acuan visual untuk pengembang/AI.

#### 01. Login

[![Halaman login](operin_mockup_screenshots/login.png)](operin_mockup_screenshots/login.png)

*Gambar 9.1. Halaman login. Sumber: mockup Operin (`index 3.html`).*

#### 02. Beranda

[![Halaman utama dan rekomendasi produk](operin_mockup_screenshots/beranda.png)](operin_mockup_screenshots/beranda.png)

*Gambar 9.2. Halaman utama dan rekomendasi produk. Sumber: mockup Operin (`index 3.html`).*

#### 03. Jelajah

[![Pencarian dan penjelajahan produk](operin_mockup_screenshots/jelajah.png)](operin_mockup_screenshots/jelajah.png)

*Gambar 9.3. Pencarian dan penjelajahan produk. Sumber: mockup Operin (`index 3.html`).*

#### 04. Detail Produk

[![Informasi lengkap produk](operin_mockup_screenshots/detail-produk.png)](operin_mockup_screenshots/detail-produk.png)

*Gambar 9.4. Informasi lengkap produk. Sumber: mockup Operin (`index 3.html`).*

#### 05. Jual Barang

[![Formulir penjualaan barang](operin_mockup_screenshots/jual.png)](operin_mockup_screenshots/jual.png)

*Gambar 9.5. Formulir penjualaan barang. Sumber: mockup Operin (`index 3.html`).*

#### 06. Chat

[![Percakapan pembeli dan penjual](operin_mockup_screenshots/chat.png)](operin_mockup_screenshots/chat.png)

*Gambar 9.6. Percakapan pembeli dan penjual. Sumber: mockup Operin (`index 3.html`).*

#### 07. Transaksi

[![Daftar transaksi](operin_mockup_screenshots/transaksi.png)](operin_mockup_screenshots/transaksi.png)

*Gambar 9.7. Daftar transaksi. Sumber: mockup Operin (`index 3.html`).*

#### 08. Detail Transaksi

[![Rincian satu transaksi](operin_mockup_screenshots/detail-transaksi.png)](operin_mockup_screenshots/detail-transaksi.png)

*Gambar 9.8. Rincian satu transaksi. Sumber: mockup Operin (`index 3.html`).*

#### 09. Pembayaran

[![Pilihan dan instruksi pembayaran](operin_mockup_screenshots/pembayaran.png)](operin_mockup_screenshots/pembayaran.png)

*Gambar 9.9. Pilihan dan instruksi pembayaran. Sumber: mockup Operin (`index 3.html`).*

#### 10. Penilaian

[![Form penilaian produk/penjual](operin_mockup_screenshots/penilaian.png)](operin_mockup_screenshots/penilaian.png)

*Gambar 9.10. Form penilaian produk/penjual. Sumber: mockup Operin (`index 3.html`).*

#### 11. Keranjang

[![Daftar barang di keranjang](operin_mockup_screenshots/keranjang.png)](operin_mockup_screenshots/keranjang.png)

*Gambar 9.11. Daftar barang di keranjang. Sumber: mockup Operin (`index 3.html`).*

#### 12. Wishlist

[![Daftar barang tersimpan](operin_mockup_screenshots/wishlist.png)](operin_mockup_screenshots/wishlist.png)

*Gambar 9.12. Daftar barang tersimpan. Sumber: mockup Operin (`index 3.html`).*

#### 13. Profil Pengguna

[![Halaman profil pengguna](operin_mockup_screenshots/profil.png)](operin_mockup_screenshots/profil.png)

*Gambar 9.13. Halaman profil pengguna. Sumber: mockup Operin (`index 3.html`).*

#### 14. Profil Penjual

[![Halaman profil penjual](operin_mockup_screenshots/profil-penjual.png)](operin_mockup_screenshots/profil-penjual.png)

*Gambar 9.14. Halaman profil penjual. Sumber: mockup Operin (`index 3.html`).*

#### 15. Notifikasi

[![Daftar notifikasi](operin_mockup_screenshots/notifikasi.png)](operin_mockup_screenshots/notifikasi.png)

*Gambar 9.15. Daftar notifikasi. Sumber: mockup Operin (`index 3.html`).*

#### 16. Modal Edit Profil

[![Dialog untuk mengubah profil](operin_mockup_screenshots/edit-profile-modal.png)](operin_mockup_screenshots/edit-profile-modal.png)

*Gambar 9.16. Dialog untuk mengubah profil. Sumber: mockup Operin (`index 3.html`).*

#### 17. Modal Pembatalan Pesanan

[![Dialog konfirmasi pembatalan](operin_mockup_screenshots/cancel-order-modal.png)](operin_mockup_screenshots/cancel-order-modal.png)

*Gambar 9.17. Dialog konfirmasi pembatalan. Sumber: mockup Operin (`index 3.html`).*

#### Screenshot Tampilan Mobile

Tampilan berikut diambil pada viewport 390 px untuk mendokumentasikan responsivitas pada perangkat smartphone.

**Beranda — Mobile**

[![Beranda versi mobile](operin_mockup_screenshots/beranda-mobile.png)](operin_mockup_screenshots/beranda-mobile.png)

**Jelajah — Mobile**

[![Jelajah versi mobile](operin_mockup_screenshots/jelajah-mobile.png)](operin_mockup_screenshots/jelajah-mobile.png)

**Detail Produk — Mobile**

[![Detail Produk versi mobile](operin_mockup_screenshots/detail-produk-mobile.png)](operin_mockup_screenshots/detail-produk-mobile.png)

**Jual Barang — Mobile**

[![Jual Barang versi mobile](operin_mockup_screenshots/jual-mobile.png)](operin_mockup_screenshots/jual-mobile.png)

**Chat — Mobile**

[![Chat versi mobile](operin_mockup_screenshots/chat-mobile.png)](operin_mockup_screenshots/chat-mobile.png)

**Transaksi — Mobile**

[![Transaksi versi mobile](operin_mockup_screenshots/transaksi-mobile.png)](operin_mockup_screenshots/transaksi-mobile.png)

**Profil Pengguna — Mobile**

[![Profil Pengguna versi mobile](operin_mockup_screenshots/profil-mobile.png)](operin_mockup_screenshots/profil-mobile.png)



---

# 10. KOREKSI KONSISTENSI ANTARA PRD DAN MOCKUP HTML

Hasil pemeriksaan menunjukkan bahwa sebagian besar fitur utama pada PRD telah memiliki padanan tampilan dalam HTML. Namun, beberapa hal berikut perlu diselaraskan agar AI/pengembang tidak salah mengartikan ruang lingkup.

| Temuan | Kondisi pada PRD | Kondisi pada `index 3.html` | Tindakan yang disarankan |
|---|---|---|---|
| Halaman FAQ | Ditulis sebagai halaman tersendiri pada 3.16 | Belum ditemukan elemen `#page-faq`; footer menampilkan tautan FAQ/Pusat Bantuan | Tegaskan bahwa FAQ adalah halaman yang masih perlu dibuat, atau ubah menjadi halaman/overlay hanya setelah mockup disediakan |
| Bantuan dan Keamanan | Disebut pada pembagian tugas bagian 4.2 | Belum ditemukan halaman khusus Bantuan/Keamanan di antara 15 page utama | Tambahkan desain dan screenshot jika memang wajib menjadi halaman tersendiri; jika hanya tautan footer, jelaskan sebagai fitur lanjutan |
| Login SSO | Dijelaskan sebagai integrasi SSO UI | HTML menampilkan antarmuka login/SSO, tetapi tampilan HTML saja tidak membuktikan autentikasi SSO telah terhubung ke layanan UI | Tulis sebagai rancangan antarmuka; status integrasi nyata harus dikonfirmasi pada backend |
| QRIS | Dijelaskan sebagai metode pembayaran | HTML menampilkan antarmuka pembayaran; PRD juga menyebut QRIS masih simulasi | Pertahankan keterangan bahwa QRIS belum terintegrasi dengan payment gateway/verifikasi nyata, kecuali sudah ada bukti integrasi |
| AI Recommend | Ditulis sebagai rekomendasi berdasarkan aktivitas dan bobot ketertarikan | HTML memberi label “AI Recommend”; kode tampilan saja belum membuktikan adanya model AI sungguhan | Jelaskan apakah rekomendasi merupakan simulasi/rule-based atau benar-benar menggunakan model AI. Jangan menyebut AI aktif jika belum diimplementasikan |
| Wishlist dan Notifikasi | PRD menjelaskan keduanya sebagai fitur | HTML memiliki halaman Wishlist dan Notifikasi; ikon notifikasi juga tersedia di navbar | Pertahankan keduanya sebagai fitur terpisah. Jangan menghapus fungsi Wishlist hanya karena ada perubahan ikon navigasi |
| Profil Penjual | Dijelaskan sebagai halaman terpisah | Ada `#page-profil-penjual` | Sertakan screenshot terpisah dari Profil Pengguna |
| Detail Transaksi dan Pembatalan | Dijelaskan dalam bagian Transaksi/Pembatalan | Ada `#page-detail-transaksi` dan modal pembatalan | Dokumentasikan halaman detail dan modal sebagai dua screenshot berbeda |
| Footer | Dijelaskan sebagai footer website | HTML menampilkan identitas Operin, Navigasi, Bantuan, FAQ/Pusat Bantuan, Panduan Keamanan, Hubungi Kami, dan hak cipta | Perbarui deskripsi footer agar sesuai dengan tautan yang terlihat pada HTML |
| Istilah responsive | Disebut “dua perangkat (2-in-1)” | CSS memiliki aturan desktop, tablet/layar menengah, dan mobile | Ganti istilah “2-in-1” menjadi “responsive design pada desktop, tablet, dan smartphone” |

**Catatan:** jika fitur pada PRD belum muncul di HTML, jangan membuat tampilan baru secara otomatis. Tandai sebagai fitur yang belum memiliki mockup dan minta konfirmasi sebelum mendesainnya.

---

# 11. INSTRUKSI KHUSUS UNTUK AI / PENGEMBANG WEBSITE

Bagian ini dapat disalin sebagai prompt saat meminta AI membangun atau merevisi website Operin.

> Kamu bertindak sebagai UI/UX designer sekaligus front-end developer. Bangun dan kembangkan website Operin, yaitu platform jual beli barang khusus mahasiswa Universitas Indonesia.
>
> **Sumber acuan wajib:**
> 1. Dokumen PRD Operin ini sebagai sumber kebutuhan fitur dan alur pengguna.
> 2. File `index 3.html` sebagai sumber utama tampilan visual, komposisi layout, komponen, dan interaksi mockup.
> 3. Screenshot yang ditempelkan pada Bagian 9 sebagai acuan visual spesifik untuk setiap halaman.
>
> **Aturan desain wajib:**
> - Gunakan font Inter sebagai satu-satunya font utama.
> - Gunakan background utama `#FFF9E6`.
> - Gunakan navbar navy `#14213D` dengan teks putih.
> - Gunakan hijau `#2D6A4F`, kuning `#FBE94D`, biru `#4A85F6`, magenta `#D73266`, dan sand `#F3CA8B` sesuai fungsi yang dijelaskan pada Bagian 8.
> - Gunakan teks utama `#1F2937`, teks sekunder `#6B7280`, dan border `#E5E7EB`.
> - Pertahankan logo, wordmark, dan maskot biawak Operin dari file HTML. Jangan mengganti identitas merek.
> - Pertahankan karakter kartu putih, sudut membulat, tombol pill, jarak antarkomponen, dan gaya ikon Phosphor Icons.
> - Jangan mengubah palet warna, font, susunan navigasi, atau gaya komponen tanpa instruksi eksplisit.
>
> **Aturan halaman:**
> - Buat setiap halaman sesuai screenshot dan deskripsi fitur yang dirujuk.
> - Cocokkan nama halaman dengan pemetaan screenshot di Bagian 9.
> - Jangan menggabungkan halaman yang berbeda hanya karena memiliki komponen serupa.
> - Pastikan alur navigasi ant halaman berjalan sesuai PRD.
> - Jika sebuah fitur disebut di PRD tetapi tidak memiliki mockup/screenshot, jangan menebak desainnya. Tandai sebagai kebutuhan yang belum memiliki referensi dan minta klarifikasi.
>
> **Aturan implementasi:**
> - Semua tombol, ikon, form, tab, filter, modal, dan tautan harus memiliki fungsi sesuai deskripsi. Hindari tombol dekoratif yang tidak bekerja.
> - Bedakan fitur yang benar-benar terintegrasi dengan fitur simulasi/prototipe. Jangan mengklaim SSO, QRIS, atau AI aktif jika belum ada integrasi yang nyata.
> - Terapkan responsive design untuk desktop, tablet, dan smartphone.
> - Jaga keterbacaan, kontras, konsistensi komponen, dan hindari horizontal overflow pada mobile.
>
> **Hasil yang diharapkan:** website Operin yang konsisten dengan mockup HTML dan screenshot, memenuhi kebutuhan fitur pada PRD, responsif, serta memiliki interaksi yang dapat diuji. Jika ada konflik antara deskripsi PRD dan tampilan mockup, laporkan konflik tersebut terlebih dahulu dan jangan memilih salah satu secara sepihak.

---

# 12. CHECKLIST FINAL SEBELUM PRD DISERAHKAN

- [ ] Seluruh 15 screenshot halaman utama telah diambil dan ditempel pada subbab terkait.
- [ ] Screenshot modal Edit Profil dan Pembatalan Pesanan telah ditambahkan.
- [ ] Screenshot mobile untuk halaman prioritas telah disertakan.
- [ ] Semua screenshot memiliki nomor, judul, dan sumber.
- [ ] Font, warna, background, tombol, kartu, dan navbar telah dijelaskan.
- [ ] Halaman FAQ dan Bantuan/Keamanan telah dikonfirmasi statusnya.
- [ ] Status implementasi SSO, QRIS, dan AI Recommend telah ditulis secara akurat.
- [ ] Nama halaman dan istilah fitur konsisten antara PRD, mockup, dan implementasi.
- [ ] Seluruh tombol dan alur utama telah diuji.
- [ ] Tampilan desktop, tablet, dan mobile telah diperiksa.

