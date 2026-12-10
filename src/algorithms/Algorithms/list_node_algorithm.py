from dataclasses import dataclass

from algorithms.Structures.node import ListNode

@dataclass
class SolutionListNode:

    @staticmethod
    def iteration_solution(head: ListNode | None) -> int:
        if head is None:
            return -1
        
        next = head.next
        value = head.value
        while next:
            value = next.value
            next = next.next

        return value

    def recursion_solution(self, head: ListNode | None) -> int:
        if head is None:
            return -1

        return self.dfs(head)

    @staticmethod
    def dfs(head: ListNode) -> int:
        if head.next is None:
            return head.value

        return SolutionListNode.dfs(head.next)
