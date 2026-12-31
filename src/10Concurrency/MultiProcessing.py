"""
MultiProcessing.py — contoh kode untuk catatan src/10Concurrency/MultiProcessing.md

Mencakup: Process, start/join, Pool (map, starmap, apply_async),
ProcessPoolExecutor, Queue, Pipe, shared memory (Value + Lock),
dan penjaga if __name__ == "__main__".

Semua contoh memakai standard library (tidak perlu package tambahan).

Jalankan:
    python3 "src/10Concurrency/MultiProcessing.py"

Catatan: angka waktu bisa berbeda tergantung CPU dan beban mesin.
"""

import multiprocessing
import time
from concurrent.futures import ProcessPoolExecutor, as_completed


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


def kerja_cpu(n):
    """Hitung jumlah kuadrat 0..n-1 (tugas berat CPU)."""
    total = 0
    for i in range(n):
        total += i * i
    return total


def kerja_kuadrat(n):
    return n * n


def kerja_tambah(a, b):
    return a + b


def tugas_queue(data, queue):
    queue.put(sum(x * x for x in data))


def tugas_pipe(conn, data):
    conn.send(sum(data))
    conn.close()


def tambah_shared(nilai, lock, jumlah):
    for _ in range(jumlah):
        with lock:
            nilai.value += 1


def main():
    # -----------------------------------------------------
    # 0. Informasi multiprocessing
    # -----------------------------------------------------
    judul("0. Informasi Multiprocessing")
    print("Jumlah CPU logis:", multiprocessing.cpu_count())
    print("Metode start    :", multiprocessing.get_start_method())
    print()
    print("Metode start yang umum:")
    print("  fork      : cepat, hanya Linux/macOS (warisan memori)")
    print("  spawn     : bersih, default Windows/macOS, agak lambat")
    print("  forkserver: proses server bersih, default di beberapa Linux")
    print("Setiap proses punya memori dan GIL sendiri.")

    # -----------------------------------------------------
    # 1. Process: start, join, hasil lewat Queue
    # -----------------------------------------------------
    judul("1. Process Dasar")
    q = multiprocessing.Queue()
    p = multiprocessing.Process(target=tugas_queue, args=(range(1, 6), q))
    print("status sebelum start:", p.is_alive())
    p.start()
    print("pid dibuat         :", p.pid is not None)
    p.join()
    print("status setelah join :", p.is_alive())
    print("exitcode           :", p.exitcode)
    print("hasil dari queue   :", q.get())
    print("(1^2 + 2^2 + 3^2 + 4^2 + 5^2 = 55)")

    # -----------------------------------------------------
    # 2. Berurutan vs Pool
    # -----------------------------------------------------
    judul("2. Berurutan vs Pool")
    N = 2_500_000

    awal = time.perf_counter()
    hasil_urut = [kerja_cpu(N), kerja_cpu(N)]
    waktu_urut = time.perf_counter() - awal

    awal = time.perf_counter()
    with multiprocessing.Pool(processes=2) as pool:
        hasil_pool = pool.map(kerja_cpu, [N, N])
    waktu_pool = time.perf_counter() - awal

    print("berurutan       :", sum(hasil_urut), f"(~{waktu_urut:.3f} detik)")
    print("pool.map        :", sum(hasil_pool), f"(~{waktu_pool:.3f} detik)")
    print("hasil sama      :", sum(hasil_urut) == sum(hasil_pool))
    print("Dua proses bisa jalan di dua inti, jadi waktu bisa lebih singkat.")

    # -----------------------------------------------------
    # 3. Pool: map, starmap, apply_async
    # -----------------------------------------------------
    judul("3. Pool: map, starmap, apply_async")
    with multiprocessing.Pool(processes=2) as pool:
        hasil_map = pool.map(kerja_kuadrat, [1, 2, 3, 4])
        hasil_starmap = pool.starmap(kerja_tambah, [(1, 2), (3, 4), (5, 6)])
        async_res = pool.apply_async(kerja_kuadrat, (7,))
        print("pool.map     :", hasil_map)
        print("pool.starmap :", hasil_starmap)
        print("apply_async  :", async_res.get(timeout=5))
    print("map          -> satu argumen per item, urutan hasil sama input")
    print("starmap      -> beberapa argumen per item (tuple)")
    print("apply_async  -> satu tugas, hasil diambil dengan .get()")

    # -----------------------------------------------------
    # 4. ProcessPoolExecutor
    # -----------------------------------------------------
    judul("4. ProcessPoolExecutor")
    with ProcessPoolExecutor(max_workers=2) as executor:
        futures = {
            i: executor.submit(kerja_cpu, 300_000)
            for i in range(4)
        }
        hasil = {}
        for fut in as_completed(futures.values()):
            # as_completed keluar sesuai urutan selesai, jadi simpan per index
            for idx, f in futures.items():
                if f is fut:
                    hasil[idx] = fut.result()
    print("index hasil   :", sorted(hasil))
    print("semua sama    :", len(set(hasil.values())) == 1)
    print("nilai         :", hasil[0])
    print("Executor punya API mirip ThreadPoolExecutor.")

    # -----------------------------------------------------
    # 5. Queue dan Pipe
    # -----------------------------------------------------
    judul("5. Queue dan Pipe")
    q2 = multiprocessing.Queue()
    p2 = multiprocessing.Process(target=tugas_queue, args=([1, 2, 3, 4], q2))
    p2.start(); p2.join()
    print("Queue menerima   :", q2.get())

    parent_conn, child_conn = multiprocessing.Pipe()
    p3 = multiprocessing.Process(target=tugas_pipe, args=(child_conn, [1, 2, 3, 4]))
    p3.start()
    child_conn.close()                # tutup ujung yang tidak dipakai di sini
    print("Pipe menerima    :", parent_conn.recv())
    parent_conn.close()
    p3.join()
    print("Queue: banyak pengirim, aman untuk banyak proses")
    print("Pipe : dua ujung, cepat untuk komunikasi dua proses")

    # -----------------------------------------------------
    # 6. Shared memory: Value dan Lock
    # -----------------------------------------------------
    judul("6. Shared Memory (Value + Lock)")
    nilai = multiprocessing.Value("i", 0)      # int bersama
    lock = multiprocessing.Lock()
    proses = [
        multiprocessing.Process(target=tambah_shared, args=(nilai, lock, 2_000))
        for _ in range(2)
    ]
    for pr in proses:
        pr.start()
    for pr in proses:
        pr.join()
    print("nilai.value:", nilai.value)
    print("Tanpa lock, dua proses bisa menulis bersamaan dan hasilnya salah.")
    print("Untuk data besar, pakai multiprocessing.Array atau shared_memory.")

    # -----------------------------------------------------
    # 7. Ringkasan
    # -----------------------------------------------------
    judul("7. Ringkasan")
    print("Process            -> satu proses baru")
    print("Pool               -> kumpulan worker, map/starmap")
    print("ProcessPoolExecutor -> API mirip ThreadPoolExecutor")
    print("Queue / Pipe       -> kirim data antar proses")
    print("Value / Array      -> data bersama (perlu Lock)")
    print()
    print("Aturan utama: bungkus kode dalam if __name__ == '__main__':")
    print("agar aman di Windows/macOS (spawn).")


if __name__ == "__main__":
    main()
