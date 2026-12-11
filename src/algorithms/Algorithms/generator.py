from dataclasses import dataclass
from random import seed, randint

@dataclass
class Random:
    BASE_STATE = -676767677
    seed: int = BASE_STATE

    def get_random_data(self, len_: int, state: str, lowest_value: int, highest_value: int) -> tuple[int]:
        if not(type(len_) is int or type(state) is str or type(lowest_value) is int or type(highest_value) is int):
            raise TypeError("Incorrect state")

        if seed != self.BASE_STATE:
            seed(self.seed)

        match state:
            case "random":
                return tuple(randint(lowest_value, highest_value) for _ in range(len_))
            case "sorted":
                return tuple(sorted([randint(lowest_value, highest_value) for _ in range(len_)]))
            case "reversed":
                return tuple(reversed([randint(lowest_value, highest_value) for _ in range(len_)]))
            case "almost_sorted":
                a = sorted([randint(lowest_value, highest_value) for _ in range(len_)])
                for i in range(len_):
                    a[(i + 1) % len_], a[i] = a[i], a[(i + 1) % len_]
                return tuple(a)
            case "duplicates":
                a = [randint(lowest_value, highest_value) for _ in range(len_)]
                for i in range(1, len_, 2):
                    a[i] = a[i - 1]
                return tuple(a)

        raise TypeError("Incorrect state")