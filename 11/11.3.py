def lcg_period(A, C, M, X0):
    x = X0
    seen = {}

    while x not in seen:
        seen[x] = len(seen)
        x = (A * x + C) % M

    return len(seen) - seen[x]

def main():
    X0 = 1

    print(f"{'A':<6} {'C':<6} {'M':<6} {'X0':<6} {'Период':<10}")
    print("-" * 40)

    for M in range(2, 17):
        for A in range(1, M):
            for C in range(M):
                T = lcg_period(A, C, M, X0)

                print(f"{A:<6} {C:<6} {M:<6} {X0:<6} {T:<10}")

    results = [
        ("Маленький", 3, 13, 15, 1, 1),
        ("Маленький", 4, 12, 15, 1, 1),
        ("Маленький", 4, 0, 15, 1, 2),

        ("Большой", 7, 1, 15, 1, 12),
        ("Большой", 7, 2, 15, 1, 12),
        ("Большой", 7, 5, 15, 1, 12),

        ("Максимальный", 1, 1, 16, 1, 16),
        ("Максимальный", 1, 3, 16, 1, 16),
        ("Максимальный", 1, 5, 16, 1, 16)
    ]

    print(f"{'Случай':<15} {'A':<6} {'C':<6} {'M':<6} {'X0':<6} {'Период':<8}")
    print("-" * 55)

    for row in results:
        name, A, C, M, X0, T = row
        print(f"{name:<15} {A:<6} {C:<6} {M:<6} {X0:<6} {T:<8}")

if __name__ == "__main__":
    main()