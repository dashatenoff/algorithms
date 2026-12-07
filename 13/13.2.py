import math
import random
import time
import matplotlib.pyplot as plt

def quick_degree(a, x, p):
    mult = 0

    if x == 0:
        return 1 % p, mult

    t = int(math.log2(x))

    d = dict()
    tmp = a
    d[0] = 1

    for i in range(0, t + 1):
        d[2**i] = tmp % p
        tmp = (tmp * tmp) % p
        mult += 1

    res = []
    deg_tmp = x

    for j in sorted(d.keys(), reverse=True):
        if j <= deg_tmp:
            res.append(d[j])
            deg_tmp -= j

    ans = 1
    for k in res:
        ans = (ans * k) % p
        mult += 1

    return ans, mult - 2

def main():

    examples = [
        (2, 10, 7),
        (3, 13, 7),
        (5, 25, 11),
        (7, 64, 13),
        (3, 100, 17),
        (2, 255, 19)
    ]

    print("ЧАСТЬ 1. КОЛИЧЕСТВО УМНОЖЕНИЙ")
    print(f"{'a':<8} {'x':<8} {'p':<8} {'log2(x)':<12} {'N':<8} {'2log2(x)':<12}")

    for a, x, p in examples:
        result, mult = quick_degree(a, x, p)
        log_x = math.log2(x)

        print(
            f"{a:<8} {x:<8} {p:<8} "
            f"{log_x:<12.2f} {mult:<8} {2 * log_x:<12.2f}"
        )

    print("\nЧАСТЬ 2. ИССЛЕДОВАНИЕ ВРЕМЕНИ РАБОТЫ")

    p_values = [10**k for k in range(3, 8)]

    times = []

    print("\nЗависимость времени от p:")
    print(f"{'p':<15} {'log2(p)':<15} {'Время (сек.)':<20} {'Время/log2(p)':<20}")

    for p in p_values:
        total_time = 0

        for _ in range(10):
            a = random.randint(1, p - 1)
            x = random.randint(1, p - 1)

            start = time.perf_counter()

            for _ in range(1000):
                quick_degree(a, x, p)

            end = time.perf_counter()
            total_time += (end - start) / 1000

        avg_time = total_time / 10
        times.append(avg_time)

        log_p = math.log2(p)
        ratio = avg_time / log_p

        print(f"{p:<15} {log_p:<15.2f} {avg_time:<20.8f} {ratio:<20.10e}")

    plt.figure(figsize=(9, 5))
    plt.plot(p_values, times, marker='o')
    plt.xlabel("Параметр p")
    plt.ylabel("Среднее время работы (сек.)")
    plt.title("Зависимость времени быстрого возведения в степень от p")
    plt.grid()
    plt.show()

if __name__ == "__main__":
    main()