import random
import math
import timeit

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
        return 0

    return 1 + max(height(root.left,), height(root.right))


def copy_tree(root):
    if root is None:
        return None

    new_root = Node(root.item)
    new_root.left = copy_tree(root.left)
    new_root.right = copy_tree(root.right)
    return new_root

def task1():
    print(
        f"{'N':<8} | {'Вставка':<12} | {'Поиск':<12} | "
        f"{'Удаление':<12} | {'Вст./NlogN':<12} | "
        f"{'Поиск/NlogN':<12} | {'Удал./NlogN':<12}"
    )

    for n in range(1000, 50000, 5000):
        values = random.sample(range(-1000000, 1000000), n)
        search_values = random.choices(values, k=n)

        def insert_test():
            root = None
            for x in values:
                if root is None:
                    root = Node(x)
                else:
                    insert(root, x)

        insert_time = timeit.timeit(insert_test, number=5) / 5

        root = None
        for x in values:
            if root is None:
                root = Node(x)
            else:
                insert(root, x)

        search_time = timeit.timeit(
            lambda: [find(root, x) for x in search_values],
            number=5
        ) / 5

        def remove_test():
            tree = copy_tree(root)
            for x in values:
                tree = remove(tree, x)

        remove_time = timeit.timeit(remove_test, number=5) / 5

        norm = n * math.log2(n)

        print(
            f"{n:<8} | {insert_time:<12.6f} | "
            f"{search_time:<12.6f} | {remove_time:<12.6f} | "
            f"{insert_time / norm:<12.8f} | "
            f"{search_time / norm:<12.8f} | "
            f"{remove_time / norm:<12.8f}"
        )

if __name__ == "__main__":
    task1()