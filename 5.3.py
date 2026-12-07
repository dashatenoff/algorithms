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
        if root.left is None:
            root.left = Node(x)
        else:
            insert(root.left, x)
    else:
        if root.right is None:
            root.right = Node(x)
        else:
            insert(root.right, x)


def remove(root, x):
    if root is None:
        return None

    if x < root.item:
        root.left = remove(root.left, x)
    elif x > root.item:
        root.right = remove(root.right, x)
    else:
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left

        min_node = root.right
        while min_node.left is not None:
            min_node = min_node.left

        root.item = min_node.item
        root.right = remove(root.right, min_node.item)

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

    return 1 + max(height(root.left), height(root.right))


def add(x, y):
    return x + y

def multiply(x, y):
    return x * y

def maximum(x, y):
    return max(x, y)

def minimum(x, y):
    return min(x, y)

def process_tree(root, op, neutral):
    if root is None:
        return neutral

    result = process_tree(root.left, op, neutral)
    result = op(result, root.item)
    result = op(result, process_tree(root.right, op, neutral))

    return result


def task3():
    values = [10, 5, 15, 3, 7, 12, 20]

    root = Node(values[0])
    for x in values[1:]:
        insert(root, x)

    print("Элементы дерева:")
    print_tree(root)
    print()

    print("Сумма:", process_tree(root, add, 0))
    print("Произведение:", process_tree(root, multiply, 1))
    print("Максимум:", process_tree(root, maximum, float('-inf')))
    print("Минимум:", process_tree(root, minimum, float('inf')))


if __name__ == "__main__":
    task3()