import time
from dataclasses import dataclass
from typing import List, Optional, Tuple
from adt.tree_node import InfoWisata, Node, build_tourism_tree
from adt.traversal import (
    inorder_iteratif,
    inorder_rekursif,
    postorder_iteratif,
    postorder_rekursif,
    preorder_iteratif,
    preorder_rekursif,
)
from services.dataset_loader import load_and_scale_dataset


@dataclass
class RecordBenchmark:
    ukuran_n: int
    total_node_pohon: int
    waktu_iteratif_us: float
    waktu_rekursif_us: Optional[float]
    selisih_us: Optional[float]
    status_rekursif: str


def jalankan_traversal_tunggal(
    root: Optional[Node],
    metode: str,
    jenis_traversal: str,
    simpan_hasil: bool,
    hasil: List[InfoWisata],
) -> int:
    """Memilih dan mengeksekusi fungsi traversal sesuai metode dan jenisnya."""
    if metode == "Rekursif":
        if jenis_traversal == "Preorder":
            return preorder_rekursif(root, simpan_hasil, hasil)
        elif jenis_traversal == "Inorder":
            return inorder_rekursif(root, simpan_hasil, hasil)
        else:
            return postorder_rekursif(root, simpan_hasil, hasil)
    else:
        if jenis_traversal == "Preorder":
            return preorder_iteratif(root, simpan_hasil, hasil)
        elif jenis_traversal == "Inorder":
            return inorder_iteratif(root, simpan_hasil, hasil)
        else:
            return postorder_iteratif(root, simpan_hasil, hasil)


def ukur_rata_rata_waktu(
    root: Node, jenis_traversal: str, metode: str, ulang: int = 10
) -> Tuple[Optional[float], int, str]:
    """
    Mengukur rata-rata running time (mikrodetik) dari `ulang` kali eksekusi murni
    tanpa pencetakan I/O agar kompleksitas waktu O(n) terukur akurat.
    """
    total_ns = 0
    total_visited = 0
    dummy_hasil: List[InfoWisata] = []

    try:
        for _ in range(ulang):
            t_mulai = time.perf_counter_ns()
            total_visited = jalankan_traversal_tunggal(
                root, metode, jenis_traversal, False, dummy_hasil
            )
            t_selesai = time.perf_counter_ns()
            total_ns += t_selesai - t_mulai

        rata_rata_us = (total_ns / ulang) / 1000.0
        return round(rata_rata_us, 3), total_visited, "Sukses"
    except RecursionError:
        return None, 0, "RecursionError (Stack Overflow)"


def jalankan_benchmark_multi_ukuran(
    filepath: str,
    daftar_ukuran_n: List[int],
    jenis_traversal: str,
    skenario: str,
    ulang: int = 10,
) -> List[RecordBenchmark]:
    """Menjalankan pengujian perbandingan Iteratif vs Rekursif pada berbagai ukuran input n."""
    tabel_hasil: List[RecordBenchmark] = []

    for n in daftar_ukuran_n:
        data_wisata, _ = load_and_scale_dataset(filepath, n, skenario)
        root = build_tourism_tree(data_wisata)

        waktu_iter, visited_iter, _ = ukur_rata_rata_waktu(
            root, jenis_traversal, "Iteratif", ulang
        )
        waktu_rek, _, status_rek = ukur_rata_rata_waktu(
            root, jenis_traversal, "Rekursif", ulang
        )

        selisih = None
        if waktu_iter is not None and waktu_rek is not None:
            selisih = round(abs(waktu_rek - waktu_iter), 3)

        tabel_hasil.append(
            RecordBenchmark(
                ukuran_n=n,
                total_node_pohon=visited_iter,
                waktu_iteratif_us=waktu_iter if waktu_iter is not None else 0.0,
                waktu_rekursif_us=waktu_rek,
                selisih_us=selisih,
                status_rekursif=status_rek,
            )
        )

    return tabel_hasil