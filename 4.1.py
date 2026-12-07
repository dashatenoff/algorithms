import time

def fib(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else: 
        res = fib(n-1) + fib(n-2)
        return res


def fib_cash(n):
    if n == 0:
        return 0

    cash = [-1] * (n + 1)
    cash[0] = 0
    cash[1] = 1

    def cal(n):
        if cash[n] != -1:
            return cash[n]

        res = cal(n - 1) + cal(n - 2)
        cash[n] = res
        return res

    return cal(n)

def fib_fly(n):
    if n == 0:
        return 0
    if n == 1:
        return 1

    pprev = 0
    prev = 1

    for i in range(2, n + 1):
        cur = pprev + prev
        pprev = prev
        prev = cur

    return cur

def measure(func, n, k):
    st = time.perf_counter()

    for i in range(k):
        func(n)

    end = time.perf_counter()

    return (end - st) / k

def main():
    for n in range(1, 40, 1):
        t1 = measure(fib, n, 1)
        print(n, t1 / 2**n)

    for n in range(1, 1000, 50):
        t2 = measure(fib_cash, n, 1)
        print(n, t2 / n)

    # for n in range(1, 1000000, 10000):
    #     t3 = measure(fib_fly, n, 1)
    #     print(n, t3 / n)

    
if __name__ == "__main__":
    main()