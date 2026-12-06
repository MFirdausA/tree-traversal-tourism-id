from typing import List, Optional
from adt.tree_node import InfoWisata, Node
from adt.stack import create_stack, is_empty_stack, peek, pop, push


# ==========================================
# 1. PREORDER TRAVERSAL (Root -> Left -> Right)
# ==========================================
def preorder_rekursif(
    root: Optional[Node], simpan_hasil: bool, hasil: List[InfoWisata]
) -> int:
    if root is None:
        return 0
    count = 1
    if simpan_hasil:
        hasil.append(root.info)
    count += preorder_rekursif(root.left, simpan_hasil, hasil)
    count += preorder_rekursif(root.right, simpan_hasil, hasil)
    return count


def preorder_iteratif(
    root: Optional[Node], simpan_hasil: bool, hasil: List[InfoWisata]
) -> int:
    if root is None:
        return 0
    count = 0
    s = create_stack()
    push(s, root)

    while not is_empty_stack(s):
        curr = pop(s)
        count += 1
        if simpan_hasil:
            hasil.append(curr.info)

        # Push anak kanan dulu agar anak kiri diproses lebih awal (LIFO)
        if curr.right is not None:
            push(s, curr.right)
        if curr.left is not None:
            push(s, curr.left)

    return count


# ==========================================
# 2. INORDER TRAVERSAL (Left -> Root -> Right)
# ==========================================
def inorder_rekursif(
    root: Optional[Node], simpan_hasil: bool, hasil: List[InfoWisata]
) -> int:
    if root is None:
        return 0
    count = inorder_rekursif(root.left, simpan_hasil, hasil)
    count += 1
    if simpan_hasil:
        hasil.append(root.info)
    count += inorder_rekursif(root.right, simpan_hasil, hasil)
    return count


def inorder_iteratif(
    root: Optional[Node], simpan_hasil: bool, hasil: List[InfoWisata]
) -> int:
    count = 0
    s = create_stack()
    curr = root

    while curr is not None or not is_empty_stack(s):
        while curr is not None:
            push(s, curr)
            curr = curr.left

        curr = pop(s)
        count += 1
        if simpan_hasil:
            hasil.append(curr.info)

        curr = curr.right

    return count


# ==========================================
# 3. POSTORDER TRAVERSAL (Left -> Right -> Root)
# ==========================================
def postorder_rekursif(
    root: Optional[Node], simpan_hasil: bool, hasil: List[InfoWisata]
) -> int:
    if root is None:
        return 0
    count = postorder_rekursif(root.left, simpan_hasil, hasil)
    count += postorder_rekursif(root.right, simpan_hasil, hasil)
    count += 1
    if simpan_hasil:
        hasil.append(root.info)
    return count


def postorder_iteratif(
    root: Optional[Node], simpan_hasil: bool, hasil: List[InfoWisata]
) -> int:
    count = 0
    s = create_stack()
    curr = root
    last_visited: Optional[Node] = None

    while curr is not None or not is_empty_stack(s):
        if curr is not None:
            push(s, curr)
            curr = curr.left
        else:
            peek_node = peek(s)
            if peek_node.right is not None and last_visited is not peek_node.right:
                curr = peek_node.right
            else:
                count += 1
                if simpan_hasil:
                    hasil.append(peek_node.info)
                last_visited = pop(s)

    return count