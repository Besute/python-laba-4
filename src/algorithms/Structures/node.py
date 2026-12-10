from dataclasses import dataclass, field

@dataclass
class ListNode:
    value: int
    next: None | ListNode = None

