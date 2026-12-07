import random
import time
import math

class Piremid():
    def __init__(self):
        self.arr = []

    def add(self, x):
        cs = 0
        cc = 0

        self.arr.append(x)
        tmp = len(self.arr) - 1

        while tmp > 0:
            par = (tmp - 1) // 2

            cc += 1
            if self.arr[par] >= self.arr[tmp]:
                break

            cs += 2
            self.arr[par], self.arr[tmp] = self.arr[tmp], self.arr[par]
            tmp = par

        return cc, cs

    def get(self):
        return self.arr[0]

    def remove(self):
        res = self.arr[0]
        cc = 0
        cs = 0

        cs += 1
        self.arr[0] = self.arr[-1]
        self.arr.pop()

        tmp = 0

        while True:
            ch1 = 2 * tmp + 1
            ch2 = 2 * tmp + 2

            if ch1 >= len(self.arr):
                break

            if ch2 >= len(self.arr):
                mch = ch1
            else:
                cc += 1
                mch = ch1 if self.arr[ch1] >= self.arr[ch2] else ch2

            cc += 1
            if self.arr[tmp] >= self.arr[mch]:
                break

            cs += 2
            self.arr[tmp], self.arr[mch] = self.arr[mch], self.arr[tmp]
            tmp = mch

        return res, cc, cs


def sort_pir(pir):
    res = []
    cc = 0
    cs = 0

    for i in range(len(pir.arr)):
        x, c, s = pir.remove()
        res.append(x)
        cc += c
        cs += s

    return res, cc, cs

def selection_sort(arr):
    cc = 0
    cs = 0

    for i in range(len(arr) - 1):
        mi = i

        for j in range(i + 1, len(arr)):
            cc += 1
            if arr[j] < arr[mi]:
                mi = j

        if mi != i:
            cs += 2
            arr[i], arr[mi] = arr[mi], arr[i]

    return arr, cc, cs


def main():
    print("ПИРАМИДАЛЬНАЯ СОРТИРОВКА")
    print("N\tN*log2(N)\tСравнения\tКонстанта\tПрисваивания\tКонстанта")

    for N in [5, 10, 15, 20, 50, 100, 500, 1000, 5000, 10000]:
        x = random.sample(range(1, 10000000), N)

        pir = Piremid()

        cc = 0
        cs = 0

        for value in x:
            c, s = pir.add(value)
            cc += c
            cs += s

        arr, c, s = sort_pir(pir)

        cc += c
        cs += s

        n_log = N * math.log2(N)

        c1 = cc / n_log
        c2 = cs / n_log

        print(
            f"{N}\t"
            f"{n_log:.2f}\t\t"
            f"{cc}\t\t"
            f"{c1:.4f}\t\t"
            f"{cs}\t\t"
            f"{c2:.4f}"
        )

    print()
    print("СОРТИРОВКА ПРЯМЫМ ВЫБОРОМ")
    print("N\tN^2\t\tСравнения\tКонстанта\tПрисваивания\tКонстанта")

    for N in [5, 10, 15, 20, 50, 100, 500, 1000, 5000, 10000]:
        x = random.sample(range(1, 10000000), N)

        arr, cc, cs = selection_sort(x)

        n2 = N 

        c1 = cc / n2
        c2 = cs / n2

        print(
            f"{N}\t"
            f"{n2}\t\t"
            f"{cc}\t\t"
            f"{c1:.4f}\t\t"
            f"{cs}\t\t"
            f"{c2:.4f}"
        )


if __name__ == "__main__":
    main()