#вывод без е в 1, 2
import random
import time

def insert(ht, m, x):
    ind = x % m
    deleted = -1

    for i in range(m):
        j = (ind + i) % m

        if ht[j] == x:
            return True

        if ht[j] == "DELETED" and deleted == -1:
            deleted = j

        if ht[j] is None:
            if deleted != -1:
                ht[deleted] = x
            else:
                ht[j] = x
            return True

    if deleted != -1:
        ht[deleted] = x
        return True

    return False


def search(ht, m, x):
    ind = x % m

    for i in range(m):
        j = (ind + i) % m

        if ht[j] is None:
            return False

        if ht[j] == x:
            return True

    return False


def delet(ht, m, x):
    ind = x % m

    for i in range(m):
        j = (ind + i) % m

        if ht[j] is None:
            return False

        if ht[j] == x:
            ht[j] = "DELETED"
            return True

    return False


def measure_insert(arr, m):
    ht = [None] * m

    start = time.perf_counter()
    for x in arr:
        insert(ht, m, x)
    end = time.perf_counter()

    return (end - start) 


def measure_search(ht, arr, m):
    start = time.perf_counter()
    for x in arr:
        search(ht, m, x)
    end = time.perf_counter()

    return (end - start) 


def measure_delete(arr, m):
    ht = [None] * m

    for x in arr:
        insert(ht, m, x)

    del_arr = arr.copy()
    random.shuffle(del_arr)

    start = time.perf_counter()
    for x in del_arr:
        delet(ht, m, x)
    end = time.perf_counter()

    return (end - start)


def main():
    print(
        f"{'Заполнение, %':>14} {'n':>8} "
        f"{'insert':>14} {'search':>14} {'delete':>14}"
    )

    m = 100000

    for percent in range(10, 101, 10):
        n = m * percent // 100
        arr = random.sample(range(m * 100), n)

        t_insert = measure_insert(arr, m)

        ht = [None] * m
        for x in arr:
            insert(ht, m, x)

        t_search = measure_search(ht, arr, m)
        t_delete = measure_delete(arr, m)

        print(
            f"{percent:14d} {n:8d} "
            f"{t_insert:14.8} "
            f"{t_search:14.8} "
            f"{t_delete:14.8}"
        )

if __name__ == "__main__":
    main()
