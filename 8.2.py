import random
import time
import math


class Node:
    def __init__(self, val):
        self.val = val
        self.ln = None
        self.rn = None
        self.h = 0

def bst_insert(r, x):
    if r is None:
        return Node(x)

    if x < r.val:
        r.ln = bst_insert(r.ln, x)
    elif x > r.val:
        r.rn = bst_insert(r.rn, x)

    return r


def bst_search(r, x):
    while r is not None:
        if x == r.val:
            return r
        elif x < r.val:
            r = r.ln
        else:
            r = r.rn

    return None


def bst_delete(r, x):
    if r is None:
        return None

    if x < r.val:
        r.ln = bst_delete(r.ln, x)
    elif x > r.val:
        r.rn = bst_delete(r.rn, x)
    else:
        if r.ln is None:
            return r.rn
        if r.rn is None:
            return r.ln

        f = r.rn
        while f.ln is not None:
            f = f.ln

        r.val = f.val
        r.rn = bst_delete(r.rn, f.val)

    return r

def height(r):
    if r is None:
        return -1
    return r.h


def balance(r):
    if r is None:
        return 0
    return height(r.ln) - height(r.rn)


def rotate_right(r):
    q = r.ln
    r.ln = q.rn
    q.rn = r

    r.h = 1 + max(height(r.ln), height(r.rn))
    q.h = 1 + max(height(q.ln), height(q.rn))

    return q


def rotate_left(r):
    q = r.rn
    r.rn = q.ln
    q.ln = r

    r.h = 1 + max(height(r.ln), height(r.rn))
    q.h = 1 + max(height(q.ln), height(q.rn))

    return q


def avl_insert(r, x):
    if r is None:
        return Node(x)

    if x < r.val:
        r.ln = avl_insert(r.ln, x)
    elif x > r.val:
        r.rn = avl_insert(r.rn, x)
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


def avl_search(r, x):
    return bst_search(r, x)


def avl_delete(r, x):
    if r is None:
        return None

    if x < r.val:
        r.ln = avl_delete(r.ln, x)
    elif x > r.val:
        r.rn = avl_delete(r.rn, x)
    else:
        if r.ln is None:
            return r.rn
        if r.rn is None:
            return r.ln

        f = r.rn
        while f.ln is not None:
            f = f.ln

        r.val = f.val
        r.rn = avl_delete(r.rn, f.val)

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


def tree_height(r):
    if r is None:
        return -1
    return 1 + max(tree_height(r.ln), tree_height(r.rn))

def main():
    sizes = [100, 500, 1000, 2000, 5000, 10000, 20000]

    print(
        f"{'n':6} | {'Высота BST':10} | {'Высота AVL':10} | "
        f"{'Вст. BST':12} | {'Вст. AVL':12} | "
        f"{'Поиск BST':12} | {'Поиск AVL':12} | "
        f"{'Удал. BST':12} | {'Удал. AVL':12}"
    )

    for n in sizes:
        values = random.sample(range(n * 10), n)
        results = {}

        for kind in ["BST", "AVL"]:
            root = None

            if kind == "BST":
                insert_func = bst_insert
                search_func = bst_search
                delete_func = bst_delete
            else:
                insert_func = avl_insert
                search_func = avl_search
                delete_func = avl_delete

            start = time.perf_counter()
            for x in values:
                root = insert_func(root, x)
            insert_time = time.perf_counter() - start

            h = tree_height(root)

            search_values = values.copy()
            random.shuffle(search_values)

            start = time.perf_counter()
            for x in search_values:
                search_func(root, x)
            search_time = time.perf_counter() - start

            delete_values = values.copy()
            random.shuffle(delete_values)

            start = time.perf_counter()
            for x in delete_values:
                root = delete_func(root, x)
            delete_time = time.perf_counter() - start

            nlogn = n * math.log2(n)

            results[kind] = (
                h,
                insert_time / nlogn,
                search_time / nlogn,
                delete_time / nlogn
            )

        bst = results["BST"]
        avl = results["AVL"]

        print(
            f"{n:6} | {bst[0]:10} | {avl[0]:10} | "
            f"{bst[1]:12.3e} | {avl[1]:12.3e} | "
            f"{bst[2]:12.3e} | {avl[2]:12.3e} | "
            f"{bst[3]:12.3e} | {avl[3]:12.3e}"
        )


if __name__ == "__main__":
    main()