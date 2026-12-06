import csv
import os
from dataclasses import replace
from typing import List, Tuple
from adt.tree_node import InfoWisata


def map_city_to_province(kota: str) -> str:
    """Memetakan nama kota pada dataset Kaggle ke provinsinya."""
    k = kota.strip().lower()
    if k in {"bandung", "bogor", "bekasi", "depok", "cirebon", "garut"}:
        return "Jawa Barat"
    if k in {"jakarta", "jakarta pusat", "jakarta selatan", "jakarta utara", "jakarta barat", "jakarta timur"}:
        return "DKI Jakarta"
    if k in {"yogyakarta", "sleman", "bantul", "gunungkidul", "kulon progo"}:
        return "DI Yogyakarta"
    if k in {"semarang", "surakarta", "magelang", "solo"}:
        return "Jawa Tengah"
    if k in {"surabaya", "malang", "batu", "banyuwangi"}:
        return "Jawa Timur"
    return "Provinsi Lainnya"


def _get_fallback_dataset() -> List[InfoWisata]:
    """Data sampel bawaan jika file data/tourism_with_id.csv belum tersedia."""
    sampel = [
        ("1", "Monumen Nasional", "Budaya", "Jakarta", 4.6, 20000),
        ("2", "Kota Tua", "Budaya", "Jakarta", 4.6, 0),
        ("3", "Dunia Fantasi", "Taman Hiburan", "Jakarta", 4.6, 270000),
        ("4", "Candi Borobudur", "Budaya", "Semarang", 4.7, 50000),
        ("5", "Candi Prambanan", "Budaya", "Yogyakarta", 4.7, 50000),
        ("6", "Jalan Malioboro", "Budaya", "Yogyakarta", 4.8, 0),
        ("7", "Taman Sari", "Budaya", "Yogyakarta", 4.6, 15000),
        ("8", "Kawah Putih", "Cagar Alam", "Bandung", 4.5, 28000),
        ("9", "Tangkuban Perahu", "Cagar Alam", "Bandung", 4.5, 30000),
        ("10", "Gedung Sate", "Budaya", "Bandung", 4.6, 5000),
        ("11", "Trans Studio Bandung", "Taman Hiburan", "Bandung", 4.5, 280000),
        ("12", "Kebun Raya Bogor", "Cagar Alam", "Bogor", 4.7, 15000),
        ("13", "Lawang Sewu", "Budaya", "Semarang", 4.6, 20000),
        ("14", "Tugu Pahlawan", "Budaya", "Surabaya", 4.5, 5000),
        ("15", "Kebun Binatang Surabaya", "Cagar Alam", "Surabaya", 4.3, 15000),
    ]
    hasil: List[InfoWisata] = []
    for pid, nama, kat, kota, rating, harga in sampel:
        hasil.append(
            InfoWisata(
                id=pid,
                nama=nama,
                level="DESTINASI",
                kategori=kat,
                kota=kota,
                provinsi=map_city_to_province(kota),
                rating=rating,
                harga=harga,
            )
        )
    return hasil


def _baca_csv_mentah(filepath: str) -> Tuple[List[InfoWisata], str]:
    """Membaca file CSV Kaggle atau mengembalikan data fallback jika file tidak ditemukan."""
    kandidat_path = [filepath, "tourism_with_id.csv"]
    path_ditemukan = next((p for p in kandidat_path if os.path.exists(p)), None)

    if path_ditemukan is None:
        return _get_fallback_dataset(), "Data Sampel Bawaan (Letakkan tourism_with_id.csv di folder data/ untuk 437 data asli)"

    data_asli: List[InfoWisata] = []
    with open(path_ditemukan, mode="r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for idx, row in enumerate(reader, start=1):
            nama_tempat = (row.get("Place_Name") or f"Destinasi {idx}").strip()
            kota = (row.get("City") or "Bandung").strip()
            kategori = (row.get("Category") or "Umum").strip()
            place_id = str(row.get("Place_Id") or idx).strip()

            try:
                rating = float(row.get("Rating") or 0.0)
            except ValueError:
                rating = 0.0

            try:
                harga = int(float(row.get("Price") or 0))
            except ValueError:
                harga = 0

            data_asli.append(
                InfoWisata(
                    id=place_id,
                    nama=nama_tempat,
                    level="DESTINASI",
                    kategori=kategori,
                    kota=kota,
                    provinsi=map_city_to_province(kota),
                    rating=rating,
                    harga=harga,
                )
            )

    if not data_asli:
        return _get_fallback_dataset(), "Data Sampel Bawaan (CSV kosong)"

    return data_asli, f"Dataset Kaggle ({path_ditemukan} — {len(data_asli)} destinasi asli)"


def load_and_scale_dataset(
    filepath: str, target_n: int, skenario: str
) -> Tuple[List[InfoWisata], str]:
    """
    Menghasilkan tepat target_n elemen InfoWisata sesuai skenario:
    - NORMAL: Mengikuti distribusi asli Provinsi & Kota pada dataset.
    - BEST_CASE: Distribusi merata ke 10 Provinsi dan 50 Kota (cabang dangkal).
    - WORST_CASE: Seluruh n destinasi dipusatkan pada 1 Provinsi & 1 Kota (right-skewed tree setinggi O(n)).
    """
    data_asli, sumber_info = _baca_csv_mentah(filepath)
    jumlah_asli = len(data_asli)
    daftar_data: List[InfoWisata] = []

    for i in range(target_n):
        idx_asli = i % jumlah_asli
        item = replace(data_asli[idx_asli])

        if i >= jumlah_asli:
            item.id = f"{item.id}_{i + 1}"
            item.nama = f"{item.nama} (Wilayah #{i + 1})"

        if skenario == "WORST_CASE":
            item.provinsi = "Jawa Barat"
            item.kota = "Kota Bandung"
        elif skenario == "BEST_CASE":
            no_prov = (i % 10) + 1
            no_kota = (i % 50) + 1
            item.provinsi = f"Provinsi-{no_prov:02d}"
            item.kota = f"Kab/Kota-{no_kota:02d}"

        daftar_data.append(item)

    return daftar_data, sumber_info