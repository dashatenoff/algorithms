import random
import time
import sys
sys.setrecursionlimit(1000000)


def quick(A, l, r, piv_type):
    if l >= r:
        return

    if piv_type == 0:
        pivot = A[l]
    elif piv_type == 1:
        pivot = A[(l + r) // 2]
    else:
        pivot = A[random.randint(l, r)]

    i = l
    j = r

    while i <= j:

        while A[i] < pivot:
            i += 1

        while A[j] > pivot:
            j -= 1

        if i <= j:
            A[i], A[j] = A[j], A[i]
            i += 1
            j -= 1

    quick(A, l, j, piv_type)
    quick(A, i, r, piv_type)


def measure(A, piv_type):
    st = time.perf_counter()

    quick(A, 0, len(A) - 1, piv_type)

    end = time.perf_counter()

    return end - st


def main():
    print(f"{'n':>6} {'d_first':>12} {'d_middle':>12} {'d_random':>12} "
          f"{'r_first':>12} {'r_middle':>12} {'r_random':>12} "
          f"{'s_first':>12} {'s_middle':>12} {'s_random':>12}")

    for n in range(1000, 10001, 500):

        arr1 = list(range(n))
        arr2 = list(range(n - 1, -1, -1))
        arr3 = [random.randint(0, 100000) for _ in range(n)]

        print(f"{n:>6}", end=" ")

        for arr in [arr1, arr2, arr3]:
            for piv_type in range(3):
                t = measure(arr.copy(), piv_type)
                print(f"{t:12.6f}", end=" ")

        print()

    for n in range(1000, 10001, 500):
        arr1 = list(range(n))
        print(n, end="\t")
        t = measure(arr1.copy(), 0)
        print(t, end="\t")
        print(t/(n**2), end="\t")
        print()


if __name__ == "__main__":
    main()