import time
import math
import random

def babl_sort(x):
    n = len(x)
    for i in range(0, n-1):
        for j in range(0, n-i-1):
            if x[j+1] < x[j]:
                x[j+1], x[j] = x[j], x[j+1]
    return x

def merge_sort(x):
    n = len(x)
    res = []
    if n == 1:
        res.append(x[0])
        return x
    elif n == 2:
        if x[1] < x[0]:
           return [x[1], x[0]]
        else: 
            return [x[0], x[1]]
    else:
        l = x[:n//2]
        r = x[n//2:]
        l = merge_sort(l)
        r = merge_sort(r)
        i = 0
        j = 0
        res = []
        while i < len(l) or j < len(r):
            if i == len(l):
                res.append(r[j])
                j += 1
            elif (j == len(r)) or l[i] < r[j]:
                res.append(l[i])
                i+=1
            else: 
                res.append(r[j])
                j+=1
    return res
    
def seq_search(x, a):
    for i in range(len(x)):
        if x[i] == a:
            return i
    return -1
            
def bin_search(x, a):
    l = 0
    r = len(x)

    while l < r:
        m = (l + r) // 2
        if x[m] == a:
            return m
        elif x[m] < a:
            l = m + 1
        elif x[m] > a:
            r = m

    return -1

def experiment(x, x_sorted, k, t_sort_babl, t_sort_merge, t_sort_builtin):
    a0 = [random.randint(1, 1000000) for _ in range(k)]

    st = time.perf_counter()
    for a in a0:
        seq_search(x, a)
    tm_seq = time.perf_counter() - st

    st = time.perf_counter()
    for a in a0:
        bin_search(x_sorted, a)
    tm_bin_search = time.perf_counter() - st

    tm_babl = t_sort_babl + tm_bin_search
    tm_merge = t_sort_merge + tm_bin_search
    tm_builtin = t_sort_builtin + tm_bin_search

    print(k, tm_seq, tm_babl, tm_merge, tm_builtin)
    return tm_seq, tm_babl, tm_merge, tm_builtin

def check_overtake(k, times, k_babl, k_merge, k_builtin):
    tm_seq, tm_babl, tm_merge, tm_builtin = times

    if k_babl is None and tm_babl < tm_seq:
        k_babl = k
        print(f"Обгон пузырьком k = {k}")

    if k_merge is None and tm_merge < tm_seq:
        k_merge = k
        print(f"Обгон слиянием k = {k}")

    if k_builtin is None and tm_builtin < tm_seq:
        k_builtin = k
        print(f"Обгон встроенной сортировкой k = {k}")

    return k_babl, k_merge, k_builtin

def main():
    N = 10000
    x = [random.randint(1, 1000000) for _ in range(N)]

    st = time.perf_counter()
    x_babl = babl_sort(x.copy())
    t_sort_babl = time.perf_counter() - st

    st = time.perf_counter()
    x_merge = merge_sort(x.copy())
    t_sort_merge = time.perf_counter() - st

    st = time.perf_counter()
    x_builtin = sorted(x.copy())
    t_sort_builtin = time.perf_counter() - st

    k_babl = None
    k_merge = None
    k_builtin = None

    for k in range(1, 100, 1):
        times = experiment(x, x_builtin, k, t_sort_babl, t_sort_merge, t_sort_builtin)
        k_babl, k_merge, k_builtin = check_overtake(k, times, k_babl, k_merge, k_builtin)

    for k in range(100, 100, 5):
        times = experiment(x, x_builtin, k, t_sort_babl, t_sort_merge, t_sort_builtin)
        k_babl, k_merge, k_builtin = check_overtake(k, times, k_babl, k_merge, k_builtin)

    for k in range(500, 000, 500): 
        times = experiment(x, x_builtin, k, t_sort_babl, t_sort_merge, t_sort_builtin)
        k_babl, k_merge, k_builtin = check_overtake(k, times, k_babl, k_merge, k_builtin)

 

if __name__ == "__main__":
    main()

