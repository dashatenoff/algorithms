import random
import math
import timeit
import sys

sys.setrecursionlimit(50000)

class Node:
    def __init__(self, item):
        self.item = item
        self.left = None
        self.right = None

def insert(root, x):
    if x <= root.item:
        if root.left == None:
            root.left = Node(x)
        else: 
            insert(root.left, x)
    else: 
        if root.right == None:
            root.right = Node(x)
        else: 
            insert(root.right, x)

def remove(root, x):
    if root is None:
        return None

    if root.item == x:
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left

        min_node = root.right
        while min_node.left is not None:
            min_node = min_node.left

        root.item = min_node.item
        root.right = remove(root.right, min_node.item)

    elif root.item < x:
        root.right = remove(root.right, x)

    else:
        root.left = remove(root.left, x)

    return root

def find(root, x):
    if root is None:
        return None

    if root.item == x:
        return root
    elif x < root.item:
        return find(root.left, x)
    else:
        return find(root.right, x)


def print_tree(root):
    if root is not None:
        print_tree(root.left)
        print(root.item, end=' ')
        print_tree(root.right)

def height(root):
    if root is None:
        return 0, 0, 0

    hl = height(root.left)[0]
    hr = height(root.right)[0]

    return 1 + max(hl, hr), hl, hr


def copy_tree(root):
    if root is None:
        return None

    new_root = Node(root.item)
    new_root.left = copy_tree(root.left)
    new_root.right = copy_tree(root.right)
    return new_root

def task2():
    print(
        f"{'N':<8} | {'Случай: H':<10} | {'Левое':<10} | "
        f"{'Правое':<10} | {'H/log2N':<10} | "
        f"{'Упор.: H':<10} | {'Левое':<10} | "
        f"{'Правое':<10} | {'H/N':<10}"
    )
    print("-" * 105)

    for n in range(1000, 10001, 1000):
        values_random = random.sample(range(-1000000, 1000000), n)
        values_sorted = list(range(n))

        root_random = Node(values_random[0])
        for x in values_random[1:]:
            insert(root_random, x)

        root_sorted = Node(values_sorted[0])
        for x in values_sorted[1:]:
            insert(root_sorted, x)

        h_random, hl_random, hr_random = height(root_random)
        h_sorted, hl_sorted, hr_sorted = height(root_sorted)

        print(
            f"{n:<8} | {h_random:<10} | {hl_random:<10} | "
            f"{hr_random:<10} | {h_random / math.log2(n):<10.2f} | "
            f"{h_sorted:<10} | {hl_sorted:<10} | "
            f"{hr_sorted:<10} | {h_sorted / n:<10.2f}"
        )

if __name__ == "__main__":
    task2()
