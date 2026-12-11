from .Algorithms.data_structure import BinaryTree

def main():
    heapq = BinaryTree()

    heapq.heappush(1)
    heapq.heappush(2)
    heapq.heappush(3)
    heapq.heappush(-4)

    print(heapq.data)

if __name__ == "__main__":
    main()