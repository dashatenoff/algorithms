import timeit
import random

class NoOrdArr():
    def __init__(self):
        self.arr = []

    def add(self, x):
        return self.arr.append(x)

    def get(self):
        m = self.arr[0]
        for i in range(1, len(self.arr)):
            if self.arr[i] > m:
                m = self.arr[i]
        return m

    def remove(self):
        mi = 0
        for i in range(1, len(self.arr)):
            if self.arr[i] > self.arr[mi]:
                mi = i       
        return self.arr.pop(mi)

class OrdArr():
    def __init__(self):
        self.arr = []

    def add(self, x):
        l = 0
        r = len(self.arr) 

        while l < r: 
            m = (l + r)//2

            if self.arr[m] < x:
                l = m + 1
            else: 
                r = m
        self.arr.insert(l, x)


    def get(self):
        return self.arr[-1]

    def remove(self):
        return self.arr.pop()

class Piremid():
    def __init__(self):
        self.arr = []

    def add(self, x):
        self.arr.append(x)
        tmp = len(self.arr) - 1

        while tmp > 0:
            par = (tmp - 1) // 2

            if self.arr[par] >= self.arr[tmp]:
                break

            self.arr[par], self.arr[tmp] = self.arr[tmp], self.arr[par]
            tmp = par

    def get(self):
        return self.arr[-1]

    def remove(self):
        res = self.arr[0]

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
                mch = ch1 if self.arr[ch1] >= self.arr[ch2] else ch2

            if self.arr[tmp] >= self.arr[mch]:
                break

            self.arr[tmp], self.arr[mch] = self.arr[mch], self.arr[tmp]
            tmp = mch

        return res

def main():
    K = 10000
    N = 10000
    x = random.sample(range(1, 10000000), N)

    print("N, NoOrdArr, OrdArr, Piremid")

    def run_noord_add():
        q = NoOrdArr()
        for value in x:
            q.add(value)

    def run_ord_add():
        q = OrdArr()
        for value in x:
            q.add(value)

    def run_piremid_add():
        q = Piremid()
        for value in x:
            q.add(value)

    t_noord_add = timeit.timeit(run_noord_add, number=1)
    t_ord_add = timeit.timeit(run_ord_add, number=1)
    t_piremid_add = timeit.timeit(run_piremid_add, number=1)

    print()
    print("ADD")
    print(N, t_noord_add, t_ord_add, t_piremid_add)

    noord = NoOrdArr()
    ord = OrdArr()
    piremid = Piremid()

    for value in x:
        noord.add(value)
        ord.add(value)
        piremid.add(value)

    def run_noord_get():
        for _ in range(K):
            noord.get()

    def run_ord_get():
        for _ in range(K):
            ord.get()

    def run_piremid_get():
        for _ in range(K):
            piremid.get()

    t_noord_get = timeit.timeit(run_noord_get, number=1)
    t_ord_get = timeit.timeit(run_ord_get, number=1)
    t_piremid_get = timeit.timeit(run_piremid_get, number=1)

    print("GET")
    print(N, t_noord_get, t_ord_get, t_piremid_get)


    noord = NoOrdArr()
    ord = OrdArr()
    piremid = Piremid()

    for value in x:
        noord.add(value)
        ord.add(value)
        piremid.add(value)

    def run_noord_remove():
        for _ in range(K):
            noord.remove()

    def run_ord_remove():
        for _ in range(K):
            ord.remove()

    def run_piremid_remove():
        for _ in range(K):
            piremid.remove()

    t_noord_remove = timeit.timeit(run_noord_remove, number=1)
    t_ord_remove = timeit.timeit(run_ord_remove, number=1)
    t_piremid_remove = timeit.timeit(run_piremid_remove, number=1)

    print("REMOVE")
    print(N, t_noord_remove, t_ord_remove, t_piremid_remove)

    def run_noord_all():
        q = NoOrdArr()

        for value in x:
            q.add(value)

        for _ in range(K):
            q.get()

        for _ in range(K):
            q.remove()

    def run_ord_all():
        q = OrdArr()

        for value in x:
            q.add(value)

        for _ in range(K):
            q.get()

        for _ in range(K):
            q.remove()

    def run_piremid_all():
        q = Piremid()

        for value in x:
            q.add(value)

        for _ in range(K):
            q.get()

        for _ in range(K):
            q.remove()

    t_noord_all = timeit.timeit(run_noord_all, number=1)
    t_ord_all = timeit.timeit(run_ord_all, number=1)
    t_piremid_all = timeit.timeit(run_piremid_all, number=1)

    print("ALL")
    print(N, t_noord_all, t_ord_all, t_piremid_all)


if __name__ == "__main__":
    main()

            


            
        
        

