
class BSTNode:
    """Representasi satu simpul pada Binary Search Tree di memori Heap."""
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BinarySearchTree:
    """Implementasi Binary Search Tree (BST) Kustom dari Nol."""
    def __init__(self):
        self.root = None

    def insert(self, key):
        """Antarmuka publik untuk menyisipkan kunci baru ke BST."""
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        if node is None:
            return BSTNode(key)
        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)
        return node

    def search(self, key):
        """Mencari apakah kunci ada di dalam BST."""
        return self._search_recursive(self.root, key)

    def _search_recursive(self, node, key):
        if node is None:
            return False
        if key == node.key:
            return True
        elif key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)

    def inorder_traversal(self):
        """Mengembalikan daftar kunci terurut ascending (L-N-R)."""
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)

    def find_min_node(self, node):
        """Mencari simpul dengan nilai kunci terkecil pada suatu subtree."""
        current = node
        while current is not None and current.left is not None:
            current = current.left
        return current

    def delete(self, key):
        """Antarmuka publik untuk menghapus simpul berdasarkan kunci."""
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node, key):
        if node is None:
            return None

        # Telusuri posisi simpul yang akan dihapus
        if key < node.key:
            node.left = self._delete_recursive(node.left, key)
        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)
        else:
            # Kasus 1 dan 2: Tidak memiliki anak kiri
            if node.left is None:
                return node.right

            # Kasus 2: Tidak memiliki anak kanan
            elif node.right is None:
                return node.left

            # Kasus 3: Memiliki dua anak
            successor = self.find_min_node(node.right)
            node.key = successor.key
            node.right = self._delete_recursive(node.right, successor.key)

        return node

    def get_height(self, node):
        """Menghitung tinggi pohon (jumlah edge terpanjang). Kosong = -1."""
        if node is None:
            return -1
        return 1 + max(self.get_height(node.left), self.get_height(node.right))

    def get_balance_factor(self, node):
        """Menghitung Balance Factor AVL = Height(Left) - Height(Right)."""
        if node is None:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    # --- FUNGSI ROTASI AVL TREE ---
    def right_rotate(self, z):
        """Melakukan Single Right Rotation untuk mengatasi kasus Left-Left
(LL)."""
        y = z.left
        t3 = y.right

    # Lakukan rotasi pointer
        y.right = z
        z.left = t3
        return y

    def left_rotate(self, z):
        """Melakukan Single Left Rotation untuk mengatasi kasus Right-Right
(RR)."""
        y = z.right
        t2 = y.left
    # Lakukan rotasi pointer
        y.left = z
        z.right = t2
        return y

#PENGUJIAN 1
if __name__ == "__main__":
    bst = BinarySearchTree()
    data = [50, 30, 70, 20, 40, 60, 80]    # Memasukkan data ke dalam BST

    for angka in data:
        bst.insert(angka)

    print("Hasil Inorder Traversal:", bst.inorder_traversal())  #Pengujian key 
    print("Pencarian angka 40:", bst.search(40))
    print("Pencarian angka 99:", bst.search(99))

#PENGUJIAN 2
if __name__ == "__main__":
    bst = BinarySearchTree()
    data = [50, 30, 70, 20, 40, 60, 80]

    for angka in data:
        bst.insert(angka)
    print("pohon awal:", bst.inorder_traversal())

#kasus 1 menghapus leaf node (20)
    bst.delete(20)
    print("n/setelah menghapus 20:", bst.inorder_traversal())
#kasus 2 menghapus anak kiri (30)
    bst.delete(30)
    print("setelah menghapus 30:", bst.inorder_traversal())
#kasus 3 menghapus anat root utama (50)
    bst.delete(50)
    print("sestelah menghapus 50:", bst.inorder_traversal())
    print("Root baru:", bst.root.key)

#PENGUJIAN 3
if __name__ == "__main__":

    bst_balanced = BinarySearchTree()
    data_balanced = [40, 20, 60, 10, 30, 50, 70]
    for angka in data_balanced:
        bst_balanced.insert(angka)

    print("BST BALANCED")
    print("Inorder:", bst_balanced.inorder_traversal())
    print("Tinggi Pohon:", bst_balanced.get_height(bst_balanced.root))
    print("Balance Factor Root:", bst_balanced.get_balance_factor(bst_balanced.root))

    bst_skewed = BinarySearchTree()
    data_skewed = [10, 20, 30, 40, 50, 60, 70]
    for angka in data_skewed:
        bst_skewed.insert(angka)

    print("\nBST SKEWED")
    print("Inorder:", bst_skewed.inorder_traversal())
    print("Tinggi Pohon:", bst_skewed.get_height(bst_skewed.root))
    print("Balance Factor Root:", bst_skewed.get_balance_factor(bst_skewed.root))

    print("\nSETELAH LEFT ROTATION")
    tinggi_sebelum = bst_skewed.get_height(bst_skewed.root)
    print("Tinggi Sebelum Rotasi:", tinggi_sebelum)
    bst_skewed.root = bst_skewed.left_rotate(bst_skewed.root)
    print("Inorder Setelah Rotasi:", bst_skewed.inorder_traversal())
    print("Tinggi Setelah Rotasi:", bst_skewed.get_height(bst_skewed.root))
    print("Root Baru:", bst_skewed.root.key)
    print("Balance Factor Root:", bst_skewed.get_balance_factor(bst_skewed.root))

