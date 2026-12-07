
import math
import random
import time
import matplotlib.pyplot as plt

def quick_degree(a, x, p):
    if x == 0:
        return 1 % p

    t = int(math.log2(x))

    d = dict()
    tmp = a
    d[0] = 1

    for i in range(0, t + 1):
        d[2**i] = tmp % p
        tmp = (tmp * tmp) % p

    res = []
    deg_tmp = x

    for j in sorted(d.keys(), reverse=True):
        if j <= deg_tmp:
            res.append(d[j])
            deg_tmp -= j

    ans = 1
    for k in res:
        ans = (ans * k) % p

    return ans

def step(y, a, p):
    m = int(math.sqrt(p)) + 1

    f_row = {}
    f = y

    for j in range(m):
        f_row.setdefault(f, j)
        f = (f * a) % p

    a_m = quick_degree(a, m, p)
    s = 1

    for i in range(m + 1):
        if s in f_row:
            j = f_row[s]
            return (i * m - j) % (p - 1)

        s = (s * a_m) % p

    return -1

def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False

    return True

def next_prime(n):
    while not is_prime(n):
        n += 1
    return n


def main():

    print("ЗАДАНИЕ 13.3. МЕТОД ШАНКСА")
    print("ИССЛЕДОВАНИЕ ВРЕМЕНИ РАБОТЫ")

    p_values = [
        next_prime(n)
        for n in [1000, 2000, 5000, 10000,
                  20000, 50000, 100000, 200000]
    ]

    times = []

    print("\nЗависимость времени от p:")
    print(f"{'p':<15} {'sqrt(p)':<15} "
          f"{'Время (сек.)':<20} {'Время/sqrt(p)':<20}")

    for p in p_values:
        total_time = 0

        for _ in range(10):
            a = random.randint(2, p - 1)
            x = random.randint(0, p - 2)
            y = pow(a, x, p)

            start = time.perf_counter()
            step(y, a, p)
            end = time.perf_counter()

            total_time += end - start

        avg_time = total_time / 10
        times.append(avg_time)

        sqrt_p = math.sqrt(p)
        ratio = avg_time / sqrt_p

        print(f"{p:<15} {sqrt_p:<15.2f} "
              f"{avg_time:<20.8f} {ratio:<20.10e}")

    plt.figure(figsize=(9, 5))
    plt.plot(p_values, times, marker='o')

    plt.xlabel("Параметр p")
    plt.ylabel("Среднее время работы (сек.)")
    plt.title("Зависимость времени работы метода Шанкса от p")

    plt.grid()
    plt.gca().ticklabel_format(axis='x', style='plain')
    plt.show()


if __name__ == "__main__":
    main()
