class HashNode:
    """Simpul Linked List untuk Separate Chaining."""

    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None

class HashTableChaining:
    """Hash Table menggunakan metode Separate Chaining."""

    def __init__(self, capacity=7):
        self.capacity = capacity
        self.buckets = [None] * capacity
        self._size = 0

    def __len__(self):
        return self._size

    def _hash(self, key):
        """Fungsi hash untuk integer dan string."""
        if isinstance(key, int):
            return key % self.capacity

        total = 0
        for ch in str(key):
            total = (total * 31 + ord(ch)) % self.capacity

        return total

    def put(self, key, value):
        """Menyimpan atau memperbarui data."""
        index = self._hash(key)
        current = self.buckets[index]

        while current is not None:
            if current.key == key:
                current.value = value
                return

            current = current.next

        new_node = HashNode(key, value)
        new_node.next = self.buckets[index]
        self.buckets[index] = new_node
        self._size += 1

    def get(self, key):
        """Mengambil nilai berdasarkan key."""
        index = self._hash(key)
        current = self.buckets[index]

        while current is not None:
            if current.key == key:
                return current.value

            current = current.next

        return None

    def delete(self, key):
        """Menghapus data berdasarkan key."""
        index = self._hash(key)
        current = self.buckets[index]
        prev = None

        while current is not None:
            if current.key == key:
                if prev is None:
                    self.buckets[index] = current.next
                else:
                    prev.next = current.next

                self._size -= 1
                return True

            prev = current
            current = current.next

        return False

class HashTableLinearProbing:
    """Hash Table menggunakan Linear Probing dan Rehashing."""

    _DELETED = object()

    def __init__(self, capacity=7, max_load_factor=0.7):
        self.capacity = capacity
        self.max_load_factor = max_load_factor
        self.keys = [None] * capacity
        self.values = [None] * capacity
        self._size = 0

    def __len__(self):
        return self._size

    def load_factor(self):
        """Menghitung Load Factor."""
        return self._size / self.capacity

    def _hash(self, key):
        """Fungsi hash untuk integer dan string."""
        if isinstance(key, int):
            return key % self.capacity

        total = 0
        for ch in str(key):
            total = (total * 31 + ord(ch)) % self.capacity

        return total

    def _rehash(self, new_capacity):
        """Memperbesar tabel dan memetakan ulang data."""
        old_keys = self.keys
        old_values = self.values

        self.capacity = new_capacity
        self.keys = [None] * new_capacity
        self.values = [None] * new_capacity
        self._size = 0

        for key, value in zip(old_keys, old_values):
            if key is not None and key is not self._DELETED:
                self.put(key, value)

    def put(self, key, value):
        """Menyimpan data menggunakan Linear Probing."""

        # Perbarui key yang sudah ada tanpa menambah ukuran.
        index = self._hash(key)

        for i in range(self.capacity):
            probe_idx = (index + i) % self.capacity
            current_key = self.keys[probe_idx]

            if current_key is None:
                break

            if current_key == key:
                self.values[probe_idx] = value
                return

        # Rehash jika penambahan melewati batas load factor.
        if (self._size + 1) / self.capacity > self.max_load_factor:
            self._rehash(self.capacity * 2)

        index = self._hash(key)
        first_deleted_idx = None

        for i in range(self.capacity):
            probe_idx = (index + i) % self.capacity
            current_key = self.keys[probe_idx]

            if current_key is self._DELETED:
                if first_deleted_idx is None:
                    first_deleted_idx = probe_idx

            elif current_key is None:
                target_idx = (
                    first_deleted_idx
                    if first_deleted_idx is not None
                    else probe_idx
                )

                self.keys[target_idx] = key
                self.values[target_idx] = value
                self._size += 1
                return

        if first_deleted_idx is not None:
            self.keys[first_deleted_idx] = key
            self.values[first_deleted_idx] = value
            self._size += 1
            return

        raise RuntimeError("Hash Table penuh!")

    def get(self, key):
        """Mencari nilai tanpa terputus oleh Tombstone."""
        index = self._hash(key)

        for i in range(self.capacity):
            probe_idx = (index + i) % self.capacity
            current_key = self.keys[probe_idx]

            if current_key is None:
                return None

            if current_key is not self._DELETED:
                if current_key == key:
                    return self.values[probe_idx]

        return None

    def delete(self, key):
        """Menghapus data dengan penanda Tombstone."""
        index = self._hash(key)

        for i in range(self.capacity):
            probe_idx = (index + i) % self.capacity
            current_key = self.keys[probe_idx]

            if current_key is None:
                return False

            if current_key == key:
                self.keys[probe_idx] = self._DELETED
                self.values[probe_idx] = None
                self._size -= 1
                return True

        return False


if __name__ == "__main__":

    # TUGAS 1: HASH TABLE CHAINING
    print("\n=== HASH TABLE CHAINING ===")

    ht = HashTableChaining(capacity=7)
    data = [10, 24, 17, 18, 31]

    for key in data:
        ht.put(key, f"val-{key}")
    for i, node in enumerate(ht.buckets):
        print(f"Bucket {i}: ", end="")
        current = node
        while current is not None:
            print(f"({current.key}: {current.value})", end=" -> ")
            current = current.next
        print("None")

    print("Jumlah data:", len(ht))
    print("Cari key 24:", ht.get(24))
    print("Hapus key 24:", ht.delete(24))
    print("Cari key 24 setelah dihapus:", ht.get(24))

    # TUGAS 2: LINEAR PROBING
    print("\n=== LINEAR PROBING ===")

    ht_linear = HashTableLinearProbing(capacity=7, max_load_factor=1.0)
    for key in data:
        ht_linear.put(key, f"val-{key}")

    print("Isi keys:", ht_linear.keys)
    print("Hapus key 24:", ht_linear.delete(24))
    print("Isi keys setelah delete:", ht_linear.keys)
    print("Cari key 17:", ht_linear.get(17))
    print("Cari key 24:", ht_linear.get(24))

    # TUGAS 3: REHASHING
    print("\n=== REHASHING OTOMATIS ===")

    ht_auto = HashTableLinearProbing(capacity=7, max_load_factor=0.7)

    for key in range(1, 11):
        kapasitas_sebelum = ht_auto.capacity
        ht_auto.put(key, key * 10)

        print(
            f"Insert {key}: "
            f"Capacity = {ht_auto.capacity}, "
            f"Load Factor = {ht_auto.load_factor():.3f}"
        )

        if ht_auto.capacity != kapasitas_sebelum:
            print(">>> REHASHING TERPICU!")

    print("\nIsi akhir:", ht_auto.keys)
    print("Jumlah data:", len(ht_auto))
    print("Capacity akhir:", ht_auto.capacity)
    print("Load Factor akhir:", ht_auto.load_factor())
