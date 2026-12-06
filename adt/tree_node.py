from dataclasses import dataclass
from typing import List, Optional


@dataclass
class InfoWisata:
    id: str
    nama: str
    level: str          # "ROOT", "PROVINSI", "KABUPATEN", atau "DESTINASI"
    kategori: str = "-"
    kota: str = "-"
    provinsi: str = "-"
    rating: float = 0.0
    harga: int = 0


class Node:
    def __init__(self, info: InfoWisata):
        self.info: InfoWisata = info
        self.left: Optional["Node"] = None    # Menunjuk ke anak pertama (firstChild)
        self.right: Optional["Node"] = None   # Menunjuk ke saudara berikutnya (nextSibling)


def alokasi_node(data: InfoWisata) -> Node:
    """Membentuk simpul baru pada pohon biner."""
    return Node(info=data)


def create_tree() -> Node:
    """Menginisialisasi simpul akar utama 'Indonesia'."""
    info_root = InfoWisata(
        id="ID-00",
        nama="Indonesia",
        level="ROOT",
    )
    return alokasi_node(info_root)


def find_sibling(first_child: Optional[Node], nama_cari: str) -> Optional[Node]:
    """Menelusuri rantai pointer right untuk mencari simpul dengan nama tertentu."""
    curr = first_child
    while curr is not None:
        if curr.info.nama == nama_cari:
            return curr
        curr = curr.right
    return None


def insert_hierarchy(root: Node, item: InfoWisata) -> None:
    """
    Menyisipkan data destinasi wisata ke dalam hierarki Provinsi > Kabupaten/Kota > Destinasi
    menggunakan kaidah Left-Child Right-Sibling (Insert First O(1) pada sibling).
    """
    # 1. Cari atau sisipkan simpul Provinsi di bawah root.left
    prov_node = find_sibling(root.left, item.provinsi)
    if prov_node is None:
        info_prov = InfoWisata(
            id=f"PROV-{item.provinsi}",
            nama=item.provinsi,
            level="PROVINSI",
            provinsi=item.provinsi,
        )
        prov_node = alokasi_node(info_prov)
        prov_node.right = root.left
        root.left = prov_node

    # 2. Cari atau sisipkan simpul Kabupaten/Kota di bawah prov_node.left
    kab_node = find_sibling(prov_node.left, item.kota)
    if kab_node is None:
        info_kab = InfoWisata(
            id=f"KAB-{item.kota}",
            nama=item.kota,
            level="KABUPATEN",
            kota=item.kota,
            provinsi=item.provinsi,
        )
        kab_node = alokasi_node(info_kab)
        kab_node.right = prov_node.left
        prov_node.left = kab_node

    # 3. Sisipkan simpul Destinasi di bawah kab_node.left
    dest_node = alokasi_node(item)
    dest_node.right = kab_node.left
    kab_node.left = dest_node


def build_tourism_tree(daftar_data: List[InfoWisata]) -> Node:
    """Membangun pohon biner lengkap dari sekumpulan data destinasi wisata."""
    root = create_tree()
    for item in daftar_data:
        insert_hierarchy(root, item)
    return root