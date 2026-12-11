import pytest

from algorithms.Algorithms.generator import Random


def test_normal():
    generator = Random(42)

    data = generator.get_random_data(40, "random", 10, 200)

    assert len(data) == 40


def test_len_bigger_than_number_of_int_numbers():
    generator = Random(42)

    data = generator.get_random_data(40, "random", 10, 20)

    assert len(data) == 40


def test_similar_seed():
    generator = Random(42)
    generator2 = Random(42)

    assert generator.get_random_data(40, "random", 10, 200) == generator2.get_random_data(40, "random", 10, 200)


def test_different_seed():
    generator = Random(42)
    generator2 = Random(67)

    assert generator.get_random_data(40, "random", 10, 200) != generator2.get_random_data(40, "random", 10, 200)


def test_random_sorted():
    generator = Random(42)
    data = generator.get_random_data(40, "sorted", 10, 200)
    ok = True
    for i in range(1, len(data)):
        if data[i - 1] > data[i]:
            ok = False

    assert ok is True


def test_random_range():
    generator = Random(42)

    assert len(generator.get_random_data(40, "reversed", 10, 200)) == 40


def test_almost_sort():
    generator = Random(42)

    assert len(generator.get_random_data(40, "almost_sorted", 10, 200)) == 40


def test_duplicates():
    generator = Random(42)
    data = generator.get_random_data(40, "sorted", 10, 200)
    ok = False
    mp = {}
    for i in data:
        if i in mp:
            ok = True
            break
        else:
            mp[i] = True

    assert ok is True


def test_incorrect_state():
    generator = Random(42)

    with pytest.raises(TypeError):
        generator.get_random_data(40, "randm", 10, 200)


def test_incorrect_argument():
    generator = Random(42)

    with pytest.raises(TypeError):
        generator.get_random_data(40, "random", 10, "200")


def test_negative_numbers():
    generator = Random(42)

    data = generator.get_random_data(40, "random", -10, 10)

    assert len(data) == 40
