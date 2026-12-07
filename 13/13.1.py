import math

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
    k = m

    f_row = []
    f = y
    for _ in range(m):
        f_row.append(f)
        f = (f * a) % p

    s_row = []
    a_m = quick_degree(a, m, p)
    s = a_m
    for _ in range(1, k + 1):
        s_row.append(s)
        s = (s * a_m) % p

    for j in range(len(f_row)):
        for i in range(len(s_row)):
            if f_row[j] == s_row[i]:
                return (i + 1) * m - j

    return -1

def enumer_dl(y, a, p):
    for i in range(p):
        if y == quick_degree(a, i, p):
            return i

def quick_degree_trace(a, x, p):
    print("\nБЫСТРОЕ ВОЗВЕДЕНИЕ В СТЕПЕНЬ")
    print(f"Вычисляем: {a}^{x} mod {p}")

    if x == 0:
        print("Показатель равен 0, ответ:", 1 % p)
        return 1 % p

    t = int(math.log2(x))

    d = dict()
    tmp = a
    d[0] = 1

    print("\n1. Построение словаря степеней двойки:")
    for i in range(0, t + 1):
        d[2**i] = tmp % p
        print(f"{a}^{2**i} mod {p} = {tmp % p}")
        tmp = (tmp * tmp) % p

    print("\n2. Разложение показателя:")
    res = []
    deg_tmp = x

    for j in sorted(d.keys(), reverse=True):
        if j <= deg_tmp:
            res.append(d[j])
            deg_tmp -= j
            print(f"Выбираем степень {j}, остаток показателя: {deg_tmp}")

    print("\n3. Перемножение выбранных остатков:")
    ans = 1

    for k in res:
        ans = (ans * k) % p
        print(f"Промежуточный результат: {ans}")

    print("\nОтвет:", ans)
    return ans

def step_trace(y, a, p):
    print("\nМЕТОД ШАГ МЛАДЕНЦА – ШАГ ВЕЛИКАНА")
    print(f"Ищем x: {a}^x mod {p} = {y}")

    m = int(math.sqrt(p)) + 1
    k = m

    print(f"\nm = {m}")
    print(f"k = {k}")
    print(f"m * k = {m * k} > {p}")

    print("\n1. Шаги младенца:")

    f_row = []
    f = y

    for j in range(m):
        f_row.append(f)
        print(f"j = {j}: {f}")
        f = (f * a) % p

    print("\n2. Шаги великана:")

    s_row = []
    a_m = quick_degree(a, m, p)
    s = a_m

    for i in range(1, k + 1):
        s_row.append(s)
        print(f"i = {i}: {s}")
        s = (s * a_m) % p

    print("\n3. Поиск совпадения:")

    for j in range(len(f_row)):
        for i in range(len(s_row)):
            print(f"f[{j}] = {f_row[j]} и s[{i}] = {s_row[i]}")

            if f_row[j] == s_row[i]:
                x = (i + 1) * m - j
                print("\nСовпадение:")
                print(f"i = {i + 1}, j = {j}")
                print(f"x = {i + 1} * {m} - {j} = {x}")
                print("Ответ:", x)
                return x

    print("Совпадений нет")
    return -1

quick_degree_trace(5, 701, 11)
step_trace(122, 79, 263)

quick_degree_trace(3, 13, 7)

y = 9
a = 2
p = 23

x1 = step_trace(y, a, p)
x2 = enumer_dl(y, a, p)

print("Метод Шенкса:", x1)
print("Полный перебор:", x2)