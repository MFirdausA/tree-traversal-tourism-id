from typing import Optional
from adt.tree_node import Node


class ElmStack:
    def __init__(self, info: Node):
        self.info: Node = info
        self.next: Optional["ElmStack"] = None


class Stack:
    def __init__(self):
        self.top: Optional[ElmStack] = None


def create_stack() -> Stack:
    return Stack()


def is_empty_stack(s: Stack) -> bool:
    return s.top is None


def push(s: Stack, p: Optional[Node]) -> None:
    if p is not None:
        elm_baru = ElmStack(p)
        elm_baru.next = s.top
        s.top = elm_baru


def pop(s: Stack) -> Optional[Node]:
    if is_empty_stack(s):
        return None
    elm_hapus = s.top
    hasil = elm_hapus.info
    s.top = elm_hapus.next
    elm_hapus.next = None
    return hasil


def peek(s: Stack) -> Optional[Node]:
    if is_empty_stack(s):
        return None
    return s.top.info