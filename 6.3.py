import hashlib
import random
import time


def hash1(x, m):
    return x % m


def hash2(x, m):
    return (x + x // m) % m

def hash2_2(x, m):
    return (x >> 10) % m

def hash3(x, m):
    data = str(x).encode()
    h = hashlib.sha256(data).digest()
    return int.from_bytes(h, "big") % m


def insert(ht, m, x, hash_func):
    ind = hash_func(x, m)
    if x not in ht[ind]:
        ht[ind].append(x)


def search(ht, m, x, hash_func):
    ind = hash_func(x, m)
    return x in ht[ind]


def delet(ht, m, x, hash_func):
    ind = hash_func(x, m)
    for i, value in enumerate(ht[ind]):
        if value == x:
            ht[ind].pop(i)
            return value
    return -1


def create_table(arr, m, hash_func):
    ht = [[] for _ in range(m)]
    for x in arr:
        insert(ht, m, x, hash_func)
    return ht


def measure_insert(arr, m, hash_func):
    ht = [[] for _ in range(m)]

    start = time.perf_counter()
    for x in arr:
        insert(ht, m, x, hash_func)
    end = time.perf_counter()

    return (end - start) / len(arr)


def measure_search(ht, arr, m, hash_func):
    start = time.perf_counter()
    for x in arr:
        search(ht, m, x, hash_func)
    end = time.perf_counter()

    return (end - start) / len(arr)


def measure_delete(arr, m, hash_func):
    ht = create_table(arr, m, hash_func)

    start = time.perf_counter()
    for x in arr:
        delet(ht, m, x, hash_func)
    end = time.perf_counter()

    return (end - start) / len(arr)


def run_experiment(arr, m, hash_func):
    ht = create_table(arr, m, hash_func)

    t_insert = measure_insert(arr, m, hash_func)
    t_search = measure_search(ht, arr, m, hash_func)
    t_delete = measure_delete(arr, m, hash_func)

    return t_insert, t_search, t_delete



def main():
    m = 1009

    functions = [
        ("hash1", hash1),
        ("hash2", hash2),
        ("hash2_2", hash2_2),
        ("hash3", hash3)
    ]

    sizes = [i for i in range(1000, 10000, 1000)]

    results = {
        "Вставка": {},
        "Поиск": {},
        "Удаление": {}
    }

    for data_type in ["Случайные", "Специальные"]:
        for n in sizes:
            if data_type == "Случайные":
                arr = random.sample(range(n * 100), n)
            else:
                arr = [i * m for i in range(n)]

            for name, func in functions:
                t_insert, t_search, t_delete = run_experiment(
                    arr, m, func
                )

                results["Вставка"][n, data_type, name] = t_insert
                results["Поиск"][n, data_type, name] = t_search
                results["Удаление"][n, data_type, name] = t_delete

    for operation in ["Вставка", "Поиск", "Удаление"]:
        print(f"\n{operation}, секунды на операцию")
        print(
            f"{'n':>7} "
            f"{'Случ. h1':>12} {'Случ. h2':>12} "
            f"{'Случ. h2_2':>12} {'Случ. h3':>12} "
            f"{'Спец. h1':>12} {'Спец. h2':>12} "
            f"{'Спец. h2_2':>12} {'Спец. h3':>12}"
        )

        for n in sizes:
            random_values = [
                results[operation][n, "Случайные", name]
                for name, _ in functions
            ]

            special_values = [
                results[operation][n, "Специальные", name]
                for name, _ in functions
            ]

            print(
                f"{n:7d} "
                + " ".join(f"{v:12.3e}" for v in random_values)
                + " "
                + " ".join(f"{v:12.3e}" for v in special_values)
            )


if __name__ == "__main__":
    main()