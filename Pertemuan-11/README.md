NAMA = NOVIA NURAHMADANI
NIM = 250403010035
KELAS A

1. Pada graf tak berarah, matriks terlihat simetris terhadap diagonal utama. Misalnya, nilai pada baris 0 kolom 1 sama dengan nilai pada baris 1 kolom 0. Hal ini terjadi karena setiap sisi dicatat dalam dua arah.
Jika directed=True, sisi dari u ke v hanya dicatat pada posisi [u][v], tanpa otomatis mengisi [v][u]. Karena itu, matriks tidak selalu simetris.
2. Graf menggunakan GraphList(directed=False) karena setiap sisi dapat dilalui dari kedua arah. 
Hasil BFS dari Malang: Malang → Surabaya → Blitar → Gresik → Mojokerto → Kediri
Hasil DFS dari Malang: Malang → Surabaya → Gresik → Mojokerto → Kediri → Blitar
Pada BFS, visited.add(neighbor) dilakukan saat simpul dimasukkan ke dalam antrean (enqueue). Tujuannya agar simpul yang sudah masuk
antrean tidak dimasukkan lagi ketika ditemukan dari simpul lain. Jika penandaan baru dilakukan saat dequeue, simpul yang masih
menunggu di antrean bisa dianggap belum dikunjungi. Akibatnya, simpul yang sama dapat masuk ke antrean beberapa kali. Dengan menandai simpul sejak enqueue, setiap simpul cukup masuk antrean satu kali sehingga penelusuran lebih efisien.
3. Metode has_cycle_undirected() digunakan untuk mendeteksi
siklus pada graf tak berarah dengan algoritma DFS. Pada jaringan kota Jawa Timur, terdapat siklus:
Malang → Surabaya → Mojokerto → Kediri → Blitar → Malang
Hasil pengujian: True
Hasil tersebut menunjukkan bahwa terdapat jalur yang kembali
ke kota awal tanpa mengulang sisi yang sama.
Metode shortest_path_bfs() digunakan untuk mencari jalur
dengan jumlah sisi paling sedikit menggunakan BFS. Hasil jalur terpendek dari Malang ke Kediri:
Malang → Blitar → Kediri
Jumlah sisi: 2
BFS menelusuri graf secara bertingkat, mulai dari simpul awal, Kemudian semua simpul yang berjarak satu sisi, dua sisi, dan
seterusnya. Karena menggunakan antrean FIFO, jalur dengan jumlah sisi lebih sedikit diperiksa terlebih dahulu. Oleh karena itu, pada graf tanpa bobot, jalur pertama yang ditemukan BFS menuju tujuan memiliki jumlah sisi paling sedikit. Sementara itu, DFS menelusuri satu cabang sedalam mungkin sebelum kembali ke cabang lain. Jalur pertama yang ditemukan DFS belum tentu merupakan jalur terpendek.

## Dokumentasi Pengujian

Berikut merupakan hasil pengujian program Binary Search Tree
dan AVL Tree menggunakan unittest.

[Hasil Pengujian BST dan AVL](hasil_pengujian_pertemuan-11.png)