import argparse

from .Algorithms.data_structure import BinaryTree

def main():
    heapq = BinaryTree()

    heapq.add(1)
    heapq.add(2)
    heapq.add(3)
    heapq.add(-4)

    print(heapq.get(), heapq.get(), heapq.get(), heapq.get())

if __name__ == "__main__":
    main()