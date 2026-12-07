import random
import timeit
from collections import deque 

class Node:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None

class LinkedList():
    def __init__(self):
        self.head = None
        self.tail = None

    def insert(self, x, i):
        new = Node(x)
        tmp = self.head
        j = 0

        while j != i and tmp != None:
            j+=1
            tmp = tmp.next

        if j != i:
            print("unvailable index")
            return

        if tmp != None:
            if tmp.prev != None:
                tmp.prev.next = new
                new.prev = tmp.prev
            else:
                self.head = new

            tmp.prev = new
            new.next = tmp
        else:
            new.prev = self.tail
            if self.tail != None:
                self.tail.next = new
            else:
                self.head = new
            self.tail = new

    def get(self, i):
        j = 0 
        tmp = self.head
        while j < i and tmp != None:
            j+=1
            tmp = tmp.next
        if j != i:
            print("unvailable index")
            return
        else: 
            return(tmp.val)

class ArrayList:
    def __init__(self):
        self.data = []

    def insert(self, x, i):
        self.data.append(None)

        j = len(self.data) - 2

        while j >= i:
            self.data[j+1] = self.data[j]
            j-=1

        self.data[i] = x

    def get(self, i):
        return self.data[i]
            
def main():
    k = 10000

    print("GET")
    print("N, ArrayList, LinkedList, list, deque")

    for N in (10, 100, 1000, 10000):
        x = [random.randint(1, 1000000) for _ in range(N)]

        al = ArrayList()
        ll = LinkedList()

        for i in range(N):
            al.insert(x[i], i)
            ll.insert(x[i], i)

        lst = x.copy()
        dq = deque(x)

        i = N - 1

        t_al = timeit.timeit(lambda: al.get(i), number=k)
        t_ll = timeit.timeit(lambda: ll.get(i), number=k)
        t_list = timeit.timeit(lambda: lst[i], number=k)
        t_deque = timeit.timeit(lambda: dq[i], number=k)

        print(N, t_al, t_ll, t_list, t_deque)

    print()
    print("INSERT")
    print("N, ArrayList, LinkedList, list, deque")

    for N in (10, 100, 1000, 10000):
        x = [random.randint(1, 1000000) for _ in range(N)]

        al = ArrayList()
        ll = LinkedList()

        for i in range(N):
            al.insert(x[i], i)
            ll.insert(x[i], i)

        lst = x.copy()
        dq = deque(x)

        t_al = timeit.timeit(lambda: al.insert(0, 0), number=k)
        t_ll = timeit.timeit(lambda: ll.insert(0, 0), number=k)
        t_list = timeit.timeit(lambda: lst.insert(0, 0), number=k)
        t_deque = timeit.timeit(lambda: dq.appendleft(0), number=k)

        print(N, t_al, t_ll, t_list, t_deque)


if __name__ == "__main__":
    main()

# GET
# N, ArrayList, LinkedList, list, deque
# 10 0.0006053000106476247 0.0047485999966738746 0.0003559000033419579 0.00043590000132098794
# 100 0.0006334999925456941 0.047871199989458546 0.0003578000032575801 0.0004284000024199486
# 1000 0.0008234999986598268 0.5005977999971947 0.0005059999966761097 0.0006449000065913424
# 10000 0.000596800004132092 4.862798500005738 0.0003634000022429973 0.00043450000521261245

# INSERT
# N, ArrayList, LinkedList, list, deque
# 10 2.4124196999910055 0.0023859999928390607 0.012807999999495223 0.00037989999691490084
# 100 2.408087000003434 0.0023766999947838485 0.012943900001118891 0.0003766000008909032
# 1000 3.037874000001466 0.0024455999955534935 0.01603369999793358 0.0003991999983554706
# 10000 8.035771900002146 0.0026018999924417585 0.04548600000271108 0.0004721000004792586