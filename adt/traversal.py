from typing import List, Optional
from adt.tree_node import InfoWisata, Node
from adt.stack import create_stack, is_empty_stack, peek, pop, push

def preorder_rekursif(root: Node, q: List[InfoWisata])-> int:
    if root is None:
        return 0
    q.append(root.info)
    return 1 + preorder_rekursif(root.left, q) + preorder_rekursif(root.right, q)


def preorder_iteratif(root: Node, q : List[InfoWisata]) -> int:
    if root is None:
        return 0
    stack = create_stack()
    push(stack, root)
    total = 0
    
    while not is_empty_stack(stack):
        rn = pop(stack)
        if rn is not None:
            q.append(rn.info)
            total = total + 1
            if rn.right is not None:
                push(stack, rn.right)
            if rn.left is not None:
                push(stack, rn.left)
                
    return total
    
    
# ==========================================
def inorder_rekursif(root : Node, q:List[InfoWisata])-> int:
    if root is None:
        return 0
    q.append(root.info)
    return inorder_rekursif(root.left, q) + 1 + inorder_rekursif(root.right, q)


def inorder_iteratif(root : Node, q: List[InfoWisata]) -> int:
    if root is None:
        return 0
    stack = create_stack()
    total = 0
    rn = root
    
    while rn is not None or not is_empty_stack(stack):
        while rn is not None:
            push(stack, rn)
            rn = rn.left
        
        rn = pop(stack)
        if rn is not None:
            q.append(rn.info)
            total = total + 1
            rn = rn.right
            
    return total


# ==========================================
# 3. POSTORDER TRAVERSAL (Left -> Right -> Root)
# ==========================================
def postorder_rekursif(root: Optional[Node], q: List[InfoWisata]) -> int:
    if root is None:
        return 0
    q.append(root.info)
    return postorder_rekursif(root.left, q) + postorder_rekursif(root.right, q) + 1



def postorder_iteratif(root: Optional[Node], q: List[InfoWisata]) -> int:
    if root is None:
        return 0
    stack = create_stack()
    rn = root
    lastVisit = None
    total = 0
    
    while rn is not None or not is_empty_stack(stack):
        if rn is not None:
            push(stack, rn)
            rn = rn.left
        else:
            top = peek(stack)
            if top.right is not None and lastVisit != top.right and top.right is not None:
                rn = top.right
            else:
                rn = pop(stack)
                if rn is not None:
                    q.append(rn.info)
                    total = total + 1
                    lastVisit = rn
                    rn = None
                    
    return total