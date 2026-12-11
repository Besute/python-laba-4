from .Decorators.decorators import benchmarking


@benchmarking
def main():
    a = [_ for _ in range(100_000_00)]

    print(a)


if __name__ == "__main__":
    main()
