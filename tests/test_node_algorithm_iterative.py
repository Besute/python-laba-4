import pytest

from algorithms.Algorithms.list_node_algorithm import SolutionListNode
from algorithms.Structures.node import ListNode

from algorithms.Errors.errors import IncorrectNode

def test_normal():
    node_head = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5, ListNode(6, ListNode(7, ListNode(8, ListNode(9)))))))))

    expect_answer = 9
    solution = SolutionListNode()

    assert solution.iteration_solution(node_head) == expect_answer

def test_empty():
    node_head = None

    solution = SolutionListNode()

    assert solution.iteration_solution(node_head) is None

def test_incorrect_type():
    node_head = str(ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5))))))

    solution = SolutionListNode()

    with pytest.raises(IncorrectNode):
        assert solution.iteration_solution(node_head)

def test_one_node():
    node_head = ListNode(1)

    expect_answer = 1
    solution = SolutionListNode()

    assert solution.iteration_solution(node_head) == expect_answer