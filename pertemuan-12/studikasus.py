
from praktikum_12 import TaskPriorityQueue

def main():

    print("=" * 55)
    print(" SISTEM ANTREAN TRIASE IGD RS KANJURUHAN MEDIKA")
    print("=" * 55)

    # Membuat objek antrean prioritas
    pq = TaskPriorityQueue()

    # Memasukkan enam pasien berdasarkan urutan kedatangan
    pasien = [
        (3, "Andi - Demam Tinggi"),
        (5, "Budi - Flu Ringan"),
        (1, "Citra - Serangan Jantung"),
        (2, "Deni - Patah Tulang"),
        (4, "Eka - Luka Ringan"),
        (1, "Fajar - Sesak Napas Berat")
    ]

    print("\n--- DATA PASIEN MASUK ---")

    for priority, nama in pasien:
        pq.insert_task(priority, nama)
        print(f"Prioritas {priority}: {nama}")

    # Menampilkan pasien berikutnya tanpa menghapus antrean
    print("\n--- FITUR PEEK NEXT PATIENT ---")

    priority, nama = pq.peek_next_patient()

    print("Pasien paling kritis berikutnya:")
    print(f"Prioritas : {priority}")
    print(f"Nama      : {nama}")

    # Memastikan peek tidak menghapus pasien
    print("\nPeek tidak menghapus pasien dari antrean.")

    # Melayani pasien berdasarkan prioritas
    print("\n--- PROSES PELAYANAN PASIEN ---")

    nomor = 1

    while not pq.is_empty():

        priority, nama = pq.get_highest_priority_task()

        print(
            f"Pasien ke-{nomor}: "
            f"Prioritas {priority} - {nama}"
        )

        nomor += 1

    print("\n--- ANTREAN SELESAI ---")
    print("Semua pasien telah dilayani.")


if __name__ == "__main__":
    main()
