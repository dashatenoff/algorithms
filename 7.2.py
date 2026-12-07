import random
import time

def hash_func(x, m):
    return ((x >> 4) + x) % m

def chain_insert(ht, m, x):
    ind = hash_func(x, m)

    if x not in ht[ind]:
        ht[ind].append(x)

    return True


def chain_search(ht, m, x):
    ind = hash_func(x, m)
    return x in ht[ind]


def chain_delet(ht, m, x):
    ind = hash_func(x, m)

    for i, v in enumerate(ht[ind]):
        if v == x:
            ht[ind].pop(i)
            return True

    return False

def open_insert(ht, m, x):
    ind = hash_func(x, m)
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


def open_search(ht, m, x):
    ind = hash_func(x, m)

    for i in range(m):
        j = (ind + i) % m

        if ht[j] is None:
            return False

        if ht[j] == x:
            return True

    return False


def open_delet(ht, m, x):
    ind = hash_func(x, m)

    for i in range(m):
        j = (ind + i) % m

        if ht[j] is None:
            return False

        if ht[j] == x:
            ht[j] = "DELETED"
            return True

    return False

def main():
    m = 50000003
    n = 5000000

    arr = random.sample(range(10**9), n)

    ht_chain = [[] for _ in range(m)]

    start = time.perf_counter()
    for x in arr:
        chain_insert(ht_chain, m, x)
    t1 = (time.perf_counter() - start) 

    start = time.perf_counter()
    for x in arr:
        chain_search(ht_chain, m, x)
    t2 = (time.perf_counter() - start) 

    del_arr = arr.copy()
    random.shuffle(del_arr)

    start = time.perf_counter()
    for x in del_arr:
        chain_delet(ht_chain, m, x)
    t3 = (time.perf_counter() - start) 


    ht_open = [None] * m

    start = time.perf_counter()
    for x in arr:
        open_insert(ht_open, m, x)
    t4 = (time.perf_counter() - start) 

    start = time.perf_counter()
    for x in arr:
        open_search(ht_open, m, x)
    t5 = (time.perf_counter() - start) 

    random.shuffle(del_arr)

    start = time.perf_counter()
    for x in del_arr:
        open_delet(ht_open, m, x)
    t6 = (time.perf_counter() - start) 

    print(f"{'Операция':<12} {'Цепочки':>15} {'Открытая адресация':>22}")
    print("-" * 52)
    print(f"{'Insert':<12} {t1:15.8} {t4:22.8}")
    print(f"{'Search':<12} {t2:15.8} {t5:22.8}")
    print(f"{'Delete':<12} {t3:15.8} {t6:22.8}")


if __name__ == "__main__":
    main()