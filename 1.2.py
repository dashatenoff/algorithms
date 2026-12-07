import time
import math
import random

def enum1(x):
    res = []
    op = 0
    st = time.perf_counter()

    for (M, N) in x:
        GCD = 1

        for i in range(2, min(M, N) + 1):
            op += 1
            if N % i == 0 and M % i == 0:
                GCD = i

        res.append(GCD)

    end = time.perf_counter()
    tm = end - st

    return op, tm   

def enum2(x):
    res = []
    op = 0
    st = time.perf_counter()

    for (M, N) in x:
        GCD = 1

        for i in range(min(M, N), 0, -1):
            op += 1
            if N % i == 0 and M % i == 0:
                GCD = i
                break

        res.append(GCD)

    end = time.perf_counter()
    tm = end - st

    return op, tm  

def euclid(x):
    res = []
    op = 0
    st = time.perf_counter()

    for (M, N) in x:

        while N > 0:
            op += 1
            M, N = N, M % N

        res.append(M)

    end = time.perf_counter()
    tm = end - st

    return op, tm  

X = []

def main():
    for _ in range(2000):
        M = random.randint(1, 100000)
        N = random.randint(1, M)
        X.append((M, N))

    print("Сложность, количество операций, время")
    print("Перебор 1 - min(M,N) : O(min(M,N))", enum1(X))
    print("Перебор min(M,N) - 1 : O(min(M,N))", enum2(X))
    print("Евклид: O(log(min(M,N)))", euclid(X))

if __name__ == "__main__":
    main()