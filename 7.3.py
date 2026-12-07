#insert(key, value)

m = 10
ht = [None] * m

def hash_func(key, m):
    return hash(key) % m

def insert(key, value):
    ind = hash_func(key, m)
    deleted = -1

    for i in range(m):
        j = (ind + i) % m

        if ht[j] is not None and ht[j] != "DELETED":
            if ht[j][0] == key:
                ht[j] = (key, value)
                return True

        if ht[j] == "DELETED" and deleted == -1:
            deleted = j

        if ht[j] is None:
            if deleted != -1:
                ht[deleted] = (key, value)
            else:
                ht[j] = (key, value)
            return True

    if deleted != -1:
        ht[deleted] = (key, value)
        return True

    return False


def search(key):
    ind = hash_func(key, m)

    for i in range(m):
        j = (ind + i) % m

        if ht[j] is None:
            return None

        if ht[j] != "DELETED" and ht[j][0] == key:
            return ht[j][1]

    return None


def delet(key):
    ind = hash_func(key, m)

    for i in range(m):
        j = (ind + i) % m

        if ht[j] is None:
            return False

        if ht[j] != "DELETED" and ht[j][0] == key:
            ht[j] = "DELETED"
            return True

    return False


def main():

    insert("apple", 100)
    insert("banana", 200)
    insert("orange", 300)

    print("apple:", search("apple"))
    print("banana:", search("banana"))

    insert("apple", 150)
    print("apple после изменения:", search("apple"))

    delet("banana")
    print("banana после удаления:", search("banana"))


if __name__ == "__main__":
    main()