import time
import math
import random

def pr(x):
    res = []
    op = 0
    st = time.perf_counter()

    for N in x:
        pr = True

        for i in range(2, N):
            op += 1
            if N % i == 0:
                pr = False
                break

        res.append(pr)

    end = time.perf_counter()
    tm = end - st

    return op, tm


def pr_odd(x):
    res = []
    op = 0
    st = time.perf_counter()

    for N in x:
        pr = True
        op += 1

        if N % 2 == 0:
            pr = False
            res.append(pr)
            continue

        for i in range(3, N, 2):
            op += 1
            if N % i == 0:
                pr = False
                break

        res.append(pr)

    end = time.perf_counter()
    tm = end - st

    return op, tm


def pr_sqrt(x):
    res = []
    op = 0
    st = time.perf_counter()

    for N in x:
        pr = True

        for i in range(2, int(math.sqrt(N)) + 1):
            op += 1
            if N % i == 0:
                pr = False
                break

        res.append(pr)

    end = time.perf_counter()
    tm = end - st

    return op, tm


def pr_sqrt_odd(x):
    res = []
    op = 0
    st = time.perf_counter()

    for N in x:
        pr = True
        op += 1

        if N % 2 == 0:
            pr = False
            res.append(pr)
            continue

        for i in range(3, int(math.sqrt(N)) + 1, 2):
            op += 1
            if N % i == 0:
                pr = False
                break

        res.append(pr)

    end = time.perf_counter()
    tm = end - st

    return op, tm

def main():
    N = [random.randint(1, 1000000) for _ in range(1000)]
    print("Сложность, количество операций, время")
    print("Обычный: O(N) ", pr(N))
    print("Нечётные: O(N) ", pr_odd(N))
    print("До sqrt: O(sqrt(N))", pr_sqrt(N))
    print("До sqrt + нечётные: O(sqrt(N))", pr_sqrt_odd(N))
    return 

if __name__ == "__main__":
    main()