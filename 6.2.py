import hashlib
import random
import math

def get_hash(x, bit):
    data = str(x).encode()
    h = hashlib.sha256(data).digest()
    h = int.from_bytes(h, byteorder="big")
    return h % (2 ** bit)

def experiment(bit):
    seen = set()
    count = 0

    while True:
        x = random.getrandbits(64)
        h = get_hash(x, bit)
        count += 1

        if h in seen:
            return count
        seen.add(h)


def main():
    table = []

    for bits in [8, 16, 24, 32, 40]:
        results = []

        for i in range(10):
            count = experiment(bits)
            results.append(count)

        average = sum(results) / len(results)
        teor = 1.25 * math.sqrt(2**bits)
        const = average / math.sqrt(2**bits)

        table.append((bits, average, teor, const))

    print(
        f"{'Длина хэша':>12} {'Среднее':>12} "
        f"{'Теоретическое':>16} {'Константа':>12}"
    )
    print("-" * 58)

    for bits, average, teor, const in table:
        print(
            f"{bits:12} {average:12.1f} "
            f"{teor:16.1f} {const:12.3f}"
        )


if __name__ == "__main__":
    main()