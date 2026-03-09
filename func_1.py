import random


def get_lucky_numbers(amount: int) -> tuple[int]:
    rand_tuple = []
    for _ in range(amount):
        rand_tuple.append(random.randint(1, 100))

    return tuple(rand_tuple)


print(get_lucky_numbers(3))
