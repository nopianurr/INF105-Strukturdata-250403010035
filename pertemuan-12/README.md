NOVIA NURAHMADANI
250403010035
KELAS A

1. Binary Heap sangat ideal direpresentasikan menggunakan Array 1D karena Binary Heap memiliki bentuk Complete Binary Tree, yaitu pohon biner yang setiap levelnya terisi penuh, kecuali kemungkinan level terakhir yang diisi dari kiri ke kanan. Dengan bentuk tersebut, setiap elemen dapat disimpan secara berurutan di dalam array tanpa memerlukan pointer left dan right seperti pada Binary Search Tree (BST).Hubungan antarindeks dapat ditentukan menggunakan rumus berikut:

Parent: (i - 1) // 2
Left Child: 2 * i + 1
Right Child: 2 * i + 2

Penggunaan Array 1D juga lebih hemat memori karena tidak membutuhkan penyimpanan pointer tambahan. Selain itu, akses elemen menjadi lebih sederhana dan efisien karena posisi parent maupun child dapat dihitung langsung berdasarkan indeks. Dengan demikian, penggunaan Array 1D sangat sesuai untuk Binary Heap karena dapat menyimpan struktur pohon secara ringkas, efisien, dan mudah dikelola.

2. A. Proses insert(95)
Array awal:
[90, 80, 70, 30, 10, 60, 50]

Langkah-langkah:
Masukkan angka 95 ke posisi paling akhir array.
[90, 80, 70, 30, 10, 60, 50, 95]
Bandingkan 95 dengan parent-nya, yaitu 30. Karena 95 lebih besar, keduanya ditukar.
[90, 80, 70, 95, 10, 60, 50, 30]
Bandingkan 95 dengan parent berikutnya, yaitu 80. Karena 95 lebih besar, keduanya ditukar.
[90, 95, 70, 80, 10, 60, 50, 30]
Bandingkan 95 dengan parent berikutnya, yaitu 90. Karena 95 lebih besar, keduanya ditukar.
[95, 90, 70, 80, 10, 60, 50, 30]
Hasil akhir insert(95):
[95, 90, 70, 80, 10, 60, 50, 30]

B. Proses extract_max()
Langkah-langkah:
Ambil elemen terbesar pada root, yaitu 95, kemudian hapus dari heap.
Pindahkan elemen terakhir, yaitu 30, ke posisi root.
[30, 90, 70, 80, 10, 60, 50]
Bandingkan 30 dengan kedua anaknya, yaitu 90 dan 70. Karena 90 merupakan nilai terbesar, tukarkan 30 dengan 90.
[90, 30, 70, 80, 10, 60, 50]
Bandingkan kembali 30 dengan kedua anaknya, yaitu 80 dan 10. Karena 80 lebih besar, tukarkan 30 dengan 80.
[90, 80, 70, 30, 10, 60, 50]
Hasil akhir extract_max():
[90, 80, 70, 30, 10, 60, 50]

Dengan demikian, operasi insert(95) menggunakan proses Heapify Up untuk mempertahankan sifat Max-Heap, sedangkan extract_max() menggunakan proses Heapify Down agar elemen terbesar tetap berada pada posisi root.

3. Variabel self._counter digunakan sebagai penanda urutan masuknya tugas atau tie-breaker ketika terdapat dua atau lebih tugas dengan nilai prioritas yang sama. Pada implementasi TaskPriorityQueue, nilai prioritas yang lebih kecil menunjukkan tugas yang lebih mendesak. Apabila terdapat dua tugas dengan prioritas yang sama, tugas yang dimasukkan lebih dahulu harus dieksekusi lebih dahulu (FIFO). Penggunaan tuple (priority, self._counter, task_name) memungkinkan MinHeap membandingkan nilai prioritas terlebih dahulu, kemudian membandingkan nilai counter apabila prioritasnya sama. Meskipun kedua tugas memiliki prioritas yang sama, tugas dengan counter 0 akan dieksekusi terlebih dahulu karena masuk ke antrean lebih awal. Jika variabel self._counter tidak digunakan, MinHeap akan membandingkan elemen berikutnya, yaitu nama tugas. Akibatnya, urutan eksekusi dapat mengikuti urutan alfabetis nama tugas, bukan urutan kedatangan tugas. Oleh karena itu, penggunaan self._counter sangat penting untuk menjaga kestabilan antrean (stable priority queue), memastikan prinsip FIFO pada prioritas yang sama, serta menghasilkan penjadwalan tugas yang lebih adil dan teratur.

## DOKUMENTASI PENGUJIAN
[HASIL PENGUJIAN](hasil_pengujian_pertemuan-12.png)



JAWABAN STUDI KASUS
## TAHAP 2
1. Dalam struktur Binary Heap yang menggunakan Array 1D dengan indeks dimulai dari 0, posisi Parent dan Child dapat ditentukan menggunakan rumus:
Parent = (i - 1) // 2
Left Child = 2 * i + 1
Right Child = 2 * i + 2

Diketahui indeks Fajar adalah 4, sehingga perhitungannya:
a. Parent
(4 - 1) // 2 = 1
Jadi, indeks Parent adalah 1.
b. Left Child
2 * 4 + 1 = 9
Jadi, indeks Left Child adalah 9.
c. Right Child
2 * 4 + 2 = 10
Jadi, indeks Right Child adalah 10.

Dengan demikian, jika Fajar berada pada indeks 4, maka Parent berada pada indeks 1, Left Child pada indeks 9, dan Right Child pada indeks 10. Indeks 9 dan 10 merupakan posisi anak yang mungkin ditempati apabila jumlah elemen heap mencukupi.

2. Pada operasi extract_min(), elemen yang berada pada indeks 0 merupakan elemen dengan prioritas tertinggi atau nilai terkecil. Setelah elemen tersebut diambil, posisi root harus diisi kembali agar struktur Complete Binary Tree tetap terjaga. Oleh karena itu, elemen paling akhir pada array dipindahkan ke indeks 0. Selanjutnya dilakukan proses Heapify Down atau Sift-Down dengan membandingkan elemen tersebut terhadap anak-anaknya hingga aturan Min-Heap kembali terpenuhi. Jika elemen root langsung dihapus dan seluruh elemen digeser ke kiri, hubungan indeks antara Parent dan Child dapat berubah sehingga struktur heap tidak lagi sesuai dengan aturan Complete Binary Tree. Selain itu, pemindahan elemen terakhir ke root lebih efisien karena tidak memerlukan pergeseran seluruh elemen. Operasi ini memiliki kompleksitas waktu O(log n), sedangkan menggeser seluruh elemen membutuhkan O(n). Dengan demikian, pemindahan elemen terakhir ke root dan dilanjutkan dengan Heapify Down merupakan cara yang lebih tepat untuk mempertahankan struktur dan sifat Min-Heap.

## TAHAP 3
1. Pada tahap ini digunakan class TaskPriorityQueue dari modul Praktikum 12 untuk membuat sistem antrean pasien IGD berdasarkan tingkat prioritas. Enam pasien dimasukkan sesuai urutan kedatangan dengan data sebagai berikut:

a. Andi - Demam tinggi - priorotas 3
b. Budi - Flu ringan - prioritas 5
c. Citra - Serangan jantung - prioritas 1
d. Deni - Patah tulang - prioritas 2
e. Eka - Luka ringan - prioritas 4
f. Fajar - Sesak nafas berat - prioritas 1

Sistem menggunakan Min-Heap sehingga pasien dengan angka prioritas paling kecil akan mendapatkan pelayanan lebih dahulu. Untuk pasien dengan tingkat prioritas yang sama, digunakan variabel counter sebagai penanda urutan kedatangan. Dengan demikian, pasien yang lebih dahulu masuk akan dilayani lebih dahulu.

2. Fitur peek_next_patient() ditambahkan untuk melihat pasien dengan prioritas tertinggi tanpa menghapusnya dari antrean. Pada pengujian, pasien yang ditampilkan adalah Citra dengan prioritas 1 karena merupakan pasien kritis yang datang lebih dahulu dibandingkan Fajar. Fitur ini memiliki kompleksitas waktu O(1) karena hanya membaca elemen root pada Min-Heap tanpa melakukan penghapusan maupun perubahan struktur heap.

3. Berdasarkan hasil eksekusi program, urutan pelayanan pasien adalah:
a. Citra - Serangan Jantung (Prioritas 1).
b. Fajar - Sesak Napas Berat (Prioritas 1).
c. Deni - Patah Tulang (Prioritas 2).
d. Andi - Demam Tinggi (Prioritas 3).
e. Eka - Luka Ringan (Prioritas 4).
f. Budi - Flu Ringan (Prioritas 5).
Hasil tersebut menunjukkan bahwa sistem berhasil mengutamakan pasien berdasarkan tingkat prioritas, bukan hanya berdasarkan urutan kedatangan.
