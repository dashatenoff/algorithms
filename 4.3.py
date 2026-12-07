def print_1_n(n):
    if n > 0:
        print_1_n(n - 1)
        print(n, end=" ")


def print_n_1(n):
    if n > 0:
        print(n, end=" ")
        print_n_1(n - 1)


def print_mn_n(n, c=None):
    if c is None:
        c = -n

    if c <= n:
        print(c, end=" ")
        print_mn_n(n, c + 1)


def print_n_mn(n, c=None):
    if c is None:
        c = n

    if c >= -n:
        print(c, end=" ")
        print_n_mn(n, c - 1)


def print_1_n_ev(n):
    if n > 0:
        print_1_n_ev(n - 1)

        if n % 2 == 0:
            print(n, end=" ")


def print_n_1_ev(n):
    if n > 0:
        if n % 2 == 0:
            print(n, end=" ")

        print_n_1_ev(n - 1)


def print_mn_n_ev(n, c=None):
    if c is None:
        c = -n

    if c <= n:

        if c % 2 == 0:
            print(c, end=" ")

        print_mn_n_ev(n, c + 1)


def print_n_mn_ev(n, c=None):
    if c is None:
        c = n

    if c >= -n:
        if c % 2 == 0:
            print(c, end=" ")

        print_n_mn_ev(n, c - 1)

def main():
    n = 10

    print("1 - n:", end=" ")
    print_1_n(n)
    print()

    print("n - 1:", end=" ")
    print_n_1(n)
    print()

    print("-n - n:", end=" ")
    print_mn_n(n)
    print()

    print("n - -n:", end=" ")
    print_n_mn(n)
    print()

    print("1 - n (even):", end=" ")
    print_1_n_ev(n)
    print()

    print("n - 1 (even):", end=" ")
    print_n_1_ev(n)
    print()

    print("-n - n (even):", end=" ")
    print_mn_n_ev(n)
    print()

    print("n - -n (even):", end=" ")
    print_n_mn_ev(n)
    print()


if __name__ == "__main__":
    main()      