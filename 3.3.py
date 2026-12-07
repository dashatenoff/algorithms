import networkx as nx
import matplotlib.pyplot as plt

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

        return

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

        return res


def sort_pir(pir):
    res = []
    cc = 0
    cs = 0

    for i in range(len(pir.arr)):
        x = pir.remove()
        res.append(x)

    return res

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

    return arr

def print_pyramid(arr):
    G = nx.Graph()

    for i in range(len(arr)):
        G.add_node(i)

        if i > 0:
            par = (i - 1) // 2
            G.add_edge(par, i)

    pos = {}

    for i in range(len(arr)):
        level = (i + 1).bit_length() - 1
        first = 2 ** level - 1
        offset = i - first
        nodes_in_level = 2 ** level

        x = (offset - nodes_in_level / 2 + 0.5) / nodes_in_level
        pos[i] = (x, -level)

    labels = {i: str(arr[i]) for i in range(len(arr))}

    nx.draw(G, pos, labels=labels, with_labels=True)
    plt.show()


def main():
    N = 24
    x = [ i for i in range(N)]

    pir = Piremid()
    
    for value in x:
        pir.add(value)

    print_pyramid(pir.arr)

if __name__ == "__main__":
    main()

            

