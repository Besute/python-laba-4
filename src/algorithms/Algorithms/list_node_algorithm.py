from dataclasses import dataclass

from algorithms.Structures.node import ListNode

from algorithms.Errors.errors import IncorrectNode

@dataclass
class SolutionListNode:

    @staticmethod
    def iteration_solution(head: ListNode | None) -> int | None:
        if type(head) is not ListNode and head is not None:
            raise IncorrectNode("Incorrect node type")

        if head is None:
            return None

        value = None
        curr_node = head
        while curr_node:
            value = curr_node.value
            curr_node = curr_node.next

        return value

    def recursion_solution(self, head: ListNode | None) -> int | None:
        if type(head) is not ListNode and head is not None:
            raise IncorrectNode("Incorrect node type")

        if head is None:
            return None

        return self.dfs(head)

    @staticmethod
    def dfs(head: ListNode | None) -> int | None:
        if head.next is None:
            return head.value

        return SolutionListNode.dfs(head.next)
