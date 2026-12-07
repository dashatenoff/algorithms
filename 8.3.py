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

def height_difference(r):
    if r is None:
        return []

    left_height = tree_height(r.ln)
    right_height = tree_height(r.rn)

    difference = abs(left_height - right_height)

    return (
        [difference]
        + height_difference(r.ln)
        + height_difference(r.rn)
    )


def balance_stats(root):
    differences = height_difference(root)

    if not differences:
        return 0, 0

    max_difference = max(differences)
    avg_difference = sum(differences) / len(differences)

    return max_difference, avg_difference

def balance_count(root, count):
    if root is None:
        return count
    b = balance(root)
    if b == -1:
        count[0] += 1
    elif b == 0:
        count[1] += 1
    else:
        count[2] += 1
    balance_count(root.ln, count)
    balance_count(root.rn, count)
    return count 

def main():
    sizes = list(range(1000, 10001, 1000))

    print(f"{'n':7} | {'bal -1':7} | {'bal 0':7} | {'bal +1':7}")

    for n in sizes: 
        val = random.sample(range(n * 10), n)
        root = None

        for x in val:
            root = avl_insert(root, x)

        count = [0, 0, 0]
        count = balance_count(root, count)

        print(f"{n:7} | {count[0]:7} | {count[1]:7} | {count[2]:7}")


    print(
        f"{'n':7} | {'BST max':8} | {'BST avg':10} | "
        f"{'AVL max':8} | {'AVL avg':10}"
    )

    for n in sizes:
        values = random.sample(range(n * 10), n)

        results = {}

        for kind in ["BST", "AVL"]:
            root = None

            if kind == "BST":
                insert_func = bst_insert
            else:
                insert_func = avl_insert

            for x in values:
                root = insert_func(root, x)

            max_diff, avg_diff = balance_stats(root)
            results[kind] = (max_diff, avg_diff)

        bst = results["BST"]
        avl = results["AVL"]

        print(
            f"{n:7} | {bst[0]:8} | {bst[1]:10.4f} | "
            f"{avl[0]:8} | {avl[1]:10.4f}"
        )


if __name__ == "__main__":
    main()