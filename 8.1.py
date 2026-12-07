import math
import random
import time

class Node:
    def __init__(self, val):
        self.val = val
        self.ln = None
        self.rn = None
        self.h = 0


def height(r):
    if r is None:
        return -1
    return r.h


def balance(r):
    if r is None:
        return 0
    return height(r.ln) - height(r.rn)


root = None

def rotate_right(r):
    q = r.ln
    t = q.rn

    q.rn = r
    r.ln = t

    r.h = 1 + max(height(r.ln), height(r.rn))
    q.h = 1 + max(height(q.ln), height(q.rn))

    return q


def rotate_left(r):
    q = r.rn
    t = q.ln

    q.ln = r
    r.rn = t

    r.h = 1 + max(height(r.ln), height(r.rn))
    q.h = 1 + max(height(q.ln), height(q.rn))

    return q


def insert(r, x):
    if r is None:
        return Node(x)

    if x < r.val:
        r.ln = insert(r.ln, x)
    elif x > r.val:
        r.rn = insert(r.rn, x)
    else:
        return r

    r.h = 1 + max(height(r.ln), height(r.rn))
    b = balance(r)

    if b > 1:
        if balance(r.ln) < 0:
            r.ln = rotate_left(r.ln)
        return rotate_right(r)

    if b < -1:
        if balance(r.rn) > 0:
            r.rn = rotate_right(r.rn)
        return rotate_left(r)

    return r


def search(x):
    r = root

    while r is not None:
        if x == r.val:
            return r
        elif x < r.val:
            r = r.ln
        else:
            r = r.rn

    return None


def delete(r, x):
    if r is None:
        return None

    elif x == r.val:
        if r.rn is None:
            return r.ln

        f = r.rn
        if f.ln is None:
            r.val = f.val
            r.rn = f.rn
        else:
            while f.ln.ln is not None:
                f = f.ln

            r.val = f.ln.val
            f.ln = f.ln.rn

    elif x < r.val:
        r.ln = delete(r.ln, x)
    else:
        r.rn = delete(r.rn, x)

    r.h = 1 + max(height(r.ln), height(r.rn))
    b = balance(r)

    if b > 1:
        if balance(r.ln) < 0:
            r.ln = rotate_left(r.ln)
        return rotate_right(r)

    if b < -1:
        if balance(r.rn) > 0:
            r.rn = rotate_right(r.rn)
        return rotate_left(r)

    return r


def main():
    sizes = [100, 500, 1000, 2000, 5000, 10000, 20000, 50000]

    print(
        f"{'Тип данных':15} | {'n':6} | {'log2(n)':8} | {'Высота':6} | "
        f"{'Вставка':10} | {'Вст./nlogn':13} | "
        f"{'Поиск':10} | {'Поиск/nlogn':13} | "
        f"{'Удаление':10} | {'Удал./nlogn':13}"
    )

    for kind in ["Случайные", "Упорядоченные"]:
        for n in sizes:
            if kind == "Случайные":
                values = random.sample(range(n * 10), n)
            else:
                values = list(range(n))

            root = None

            start = time.perf_counter()
            for x in values:
                root = insert(root, x)
            insert_time = time.perf_counter() - start

            tree_height = height(root)

            search_values = values.copy()
            random.shuffle(search_values)

            start = time.perf_counter()
            for x in search_values:
                search(x)
            search_time = time.perf_counter() - start

            delete_values = values.copy()
            random.shuffle(delete_values)

            start = time.perf_counter()
            for x in delete_values:
                root = delete(root, x)
            delete_time = time.perf_counter() - start

            nlogn = n * math.log2(n)

            print(
                f"{kind:15} | {n:6} | {math.log2(n):8.2f} | {tree_height:6} | "
                f"{insert_time:10.6f} | {insert_time / nlogn:13.6e} | "
                f"{search_time:10.6f} | {search_time / nlogn:13.6e} | "
                f"{delete_time:10.6f} | {delete_time / nlogn:13.6e}"
            )


if __name__ == "__main__":
    main()
