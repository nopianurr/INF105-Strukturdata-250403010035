NOVIA NURAHMADAI
250403010035
KELAS A

1. Operasi inorder traversal pada Binary Search Tree (BST) selalu menghasilkan urutan elemen dari kecil ke besar (ascending) karena dikendalikan oleh aturan penempatan data pada BST dan urutan langkah dari traversal itu sendiri.
Bagaimana pun urutan data saat pertama kali dimasukkan, struktur BST akan selalu mematuhi aturan baku yang berujung pada hasil terurut saat dibaca menggunakan inorder dan adanya kesesuaian antara aturan struktur Binary Search Tree (BST) dan pola pembacaan algoritmanya.
2. In-Order Predecessor merupakan simpul yang memiliki nilai terbesar pada subtree sebelah kiri dari simpul yang akan dihapus. Sebaliknya, In-Order Successor merupakan simpul yang memiliki nilai terkecil pada subtree sebelah kanan. Keduanya dapat digunakan untuk menggantikan simpul yang memiliki dua anak karena nilai tersebut memenuhi aturan dasar Binary Search Tree (BST), yaitu seluruh nilai pada subtree kiri harus lebih kecil dan seluruh nilai pada subtree kanan harus lebih besar daripada nilai root. Sebagai contoh, ketika simpul 50 dihapus, In-Order Predecessor yang dapat digunakan adalah 40, sedangkan In-Order Successor adalah 60. Penggunaan salah satu dari kedua nilai tersebut tetap mempertahankan urutan BST sehingga struktur pohon tetap valid.
3. Pustaka standar modern seperti std::map pada C++ dan TreeMap pada Java umumnya menggunakan struktur data Red-Black Tree karena memiliki keseimbangan performa antara operasi pencarian, penyisipan, dan penghapusan data.Meskipun AVL Tree memiliki keseimbangan yang lebih ketat sehingga proses pencarian dapat sedikit lebih cepat, struktur tersebut berpotensi membutuhkan lebih banyak rotasi ketika terjadi penyisipan atau penghapusan simpul.
Sebaliknya, Red-Black Tree memiliki aturan keseimbangan yang lebih fleksibel sehingga proses perubahan data umumnya membutuhkan lebih sedikit rotasi. Hal ini membuat Red-Black Tree lebih sesuai untuk struktur penyimpanan key-value yang sering melakukan berbagai operasi secara bersamaan. Dengan demikian, Red-Black Tree dipilih bukan karena selalu lebih cepat daripada AVL Tree, melainkan karena mampu memberikan performa yang lebih seimbang dan efisien untuk penggunaan umum.


## Dokumentasi Pengujian

Berikut merupakan hasil pengujian program Binary Search Tree
dan AVL Tree menggunakan unittest.

[Hasil Pengujian BST dan AVL](hasil_pengujian.png)