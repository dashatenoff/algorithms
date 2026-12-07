import time
import random

def insert(ht, m, x):
    ind = x % m
    if x not in ht[ind]:
        ht[ind].append(x)


def search(ht, m, x):
    ind = x % m
    if x in ht[ind]:
        return True
    return False


def delet(ht, m, x):
    ind = x % m
    for i, v in enumerate(ht[ind]):
        if v == x:
            ht[ind].pop(i)
            return v
    return -1


def print_table(ht):
    for chain in ht:
        for x in chain:
            print(x, end=' ')
    print()


def print_chain(ht):
    for i, chain in enumerate(ht):
        print(f'{i} : ', end='')
        for x in chain:
            print(x, end=' ')
        print()

def measure_insert(arr, m):
    ht = [[] for _ in range(m)]

    start = time.perf_counter()
    for x in arr:
        insert(ht, m, x)
    end = time.perf_counter()

    return (end - start) / len(arr)


def measure_search(ht, m, arr):
    start = time.perf_counter()
    for x in arr:
        search(ht, m, x)
    end = time.perf_counter()

    return (end - start) / len(arr)


def measure_delete(ht, arr, m):
    start = time.perf_counter()
    for x in arr:
        delet(ht, m, x)
    end = time.perf_counter()

    return (end - start) / len(arr)


def main():

    print(
        f"{'n':>8} {'insert':>14} "
        f"{'search':>14} {'delete':>14}"
    )

    for n in range(1000, 10001, 1000):
        m = n
        # arr = random.sample(range(n * 100), n)
        arr = [ i * m for i in range(n)]

        ht = [[] for _ in range(m)]
        for x in arr:
            insert(ht, m, x)

        

        t_insert = measure_insert(arr, m)
        t_search = measure_search(ht, m, arr)
        t_delete = measure_delete(ht, arr, m)

        print(
            f"{n:8d} {t_insert:14.8e} "
            f"{t_search:14.8e} {t_delete:14.8e}"
        )

    m = 10
    ht = [[] for _ in range(m)]
    for x in arr[:30]:
        insert(ht, m, x)

    print_table(ht)
    print_chain(ht)

if __name__ == "__main__":
    main()