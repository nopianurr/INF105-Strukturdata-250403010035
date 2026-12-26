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