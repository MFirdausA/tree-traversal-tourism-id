from typing import List, Optional
from adt.tree_node import InfoWisata, Node
from adt.stack import create_stack, is_empty_stack, peek, pop, push

def preorder_rekursif(root: Node, q: List[InfoWisata])-> int:
    if root is None:
        return 0
    q.append(root.info)
    return 1 + preorder_rekursif(root.left, q) + preorder_rekursif(root.right, q)


def preorder_iteratif
# ==========================================
def inorder_rekursif(root : Node, q:List[InfoWisata])-> int:
    if root is None:
        return 0
    q.append(root.info)
    return inorder_rekursif(root.left, q) + 1 + inorder_rekursif(root.right, q)


def inorder_iteratif


# ==========================================
# 3. POSTORDER TRAVERSAL (Left -> Right -> Root)
# ==========================================
def postorder_rekursif(root: Optional[Node], q: List[InfoWisata]) -> int:
    if root is None:
        return 0
    q.append(root.info)
    return postorder_rekursif(root.left, q) + postorder_rekursif(root.right, q) + 1



def postorder_iteratif