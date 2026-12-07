import random
import timeit

class Unord():
    def __init__(self):
        self.arr = []

    def add(self, x):
        self.arr.append(x)

    def contains(self, x):
        for i in range(len(self.arr)):
            if self.arr[i] == x:
                return i
        return False
    
    def remove(self, x):
        i = self.contains(x)
        if i != False:
            self.arr.pop(i)

class Ord():       
    def __init__(self):
        self.arr = []

    def add(self, x):
        for i in range(len(self.arr)):
            if self.arr[i] == x:
                return
            if self.arr[i] > x:
                self.arr.insert(i, x)
                return
        self.arr.append(x)

    def contains(self, x):
        l = 0
        r = len(self.arr)

        while l < r:
            m = (l + r) // 2
            if self.arr[m] == x:
                return m
            elif self.arr[m] < x:
                l = m + 1
            elif self.arr[m] > x:
                r = m

        return -1
    
    def remove(self, x):
        i = self.contains(x)
        if i != -1:
            self.arr.pop(i)

def main():
    k = 10000

    for p_add, p_remove, p_contains in (
        (80, 10, 10),
        (10, 10, 80),
        (10, 80, 10),
        (33, 33, 34)
    ):
        print()
        print(f"ADD {p_add}%, REMOVE {p_remove}%, CONTAINS {p_contains}%")
        print("N, Unord, Ord")

        N = 10000
        x = [random.randint(1, 1000000) for _ in range(N)]
        current = set(x)

        unord = Unord()
        ord = Ord()

        for value in x:
            unord.add(value)
            ord.add(value)

        requests = []

        for _ in range(k):
            r = random.randint(1, 100)

            if r <= p_add:
                value = random.randint(1, 1000000)
                while value in current:
                    value = random.randint(1, 1000000)

                requests.append(("add", value))
                current.add(value)

            elif r <= p_add + p_remove:
                value = random.choice(list(current))
                requests.append(("remove", value))
                current.remove(value)

            else:
                value = random.randint(1, 1000000)
                requests.append(("contains", value))

        def run_unord():
            for operation, value in requests:
                if operation == "add":
                    unord.add(value)
                elif operation == "remove":
                    unord.remove(value)
                else:
                    unord.contains(value)

        def run_ord():
            for operation, value in requests:
                if operation == "add":
                    ord.add(value)
                elif operation == "remove":
                    ord.remove(value)
                else:
                    ord.contains(value)

        t_unord = timeit.timeit(run_unord, number=1)
        t_ord = timeit.timeit(run_ord, number=1)

        print(N, t_unord, t_ord)      

if __name__ == "__main__":
    main()


            