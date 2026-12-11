import pytest

from algorithms.Algorithms.data_structure import BinaryTree

def test_normal():
    heapq = BinaryTree()

    heapq.heappush(1)
    heapq.heappush(2)
    heapq.heappush(3)
    heapq.heappush(-4)

    assert (heapq.get(), heapq.get(), heapq.get(), heapq.get()) == (-4, 1, 2, 3)



def test_empty():
    heapq = BinaryTree()

    with pytest.raises(IndexError):
        assert heapq.get()

def test_similar():
    heapq1 = BinaryTree()
    heapq2 = BinaryTree()

    heapq1.heappush(1)
    heapq1.heappush(2)
    heapq2.heappush(2)
    heapq2.heappush(1)

    assert (heapq1 == heapq2) == 1

def test_not_similar():
    heapq1 = BinaryTree()
    heapq2 = BinaryTree()

    heapq1.heappush(1)
    heapq1.heappush(2)
    heapq2.heappush(2)
    heapq2.heappush(-1)

    assert (heapq1 != heapq2) == 1

def test_len():
    heapq1 = BinaryTree()

    heapq1.heappush(1)
    heapq1.heappush(2)
    heapq1.heappush(2)
    heapq1.heappush(-1)

    assert len(heapq1) == 4