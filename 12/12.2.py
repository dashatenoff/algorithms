
import math
import os


def lzw_compress(data):
    dictionary = {bytes([i]): i for i in range(256)}
    next_code = 256

    result = []
    w = b''

    for byte in data:
        k = bytes([byte])
        wk = w + k

        if wk in dictionary:
            w = wk
        else:
            result.append(dictionary[w])

            if next_code < 65536:
                dictionary[wk] = next_code
                next_code += 1

            w = k

    if w:
        result.append(dictionary[w])

    compressed = b''.join(
        code.to_bytes(2, byteorder='big')
        for code in result
    )

    return compressed


def lzw_decompress(compressed):
    dictionary = {i: bytes([i]) for i in range(256)}
    next_code = 256

    codes = [
        int.from_bytes(compressed[i:i + 2], byteorder='big')
        for i in range(0, len(compressed), 2)
    ]

    if not codes:
        return b''

    w = dictionary[codes[0]]
    result = bytearray(w)

    for code in codes[1:]:
        if code in dictionary:
            entry = dictionary[code]
        elif code == next_code:
            entry = w + w[:1]
        else:
            raise ValueError("Некорректный код")

        result.extend(entry)

        if next_code < 65536:
            dictionary[next_code] = w + entry[:1]
            next_code += 1

        w = entry

    return bytes(result)


def read(path):
    with open(path, "rb") as file:
        data = file.read()

    return data, b''


def entropy(freq):
    total = sum(freq.values())

    if total == 0:
        return 0

    H = 0
    for c in freq.values():
        p = c / total
        H -= p * math.log2(p)

    return H


def freq_count(data):
    freq = {}

    for x in data:
        freq[x] = freq.get(x, 0) + 1

    return freq


def huffman(freq, data):
    nodes = [(c, v) for v, c in freq.items()]

    if not nodes:
        return b''

    while len(nodes) > 1:
        nodes.sort(key=lambda x: x[0])

        c1, v1 = nodes.pop(0)
        c2, v2 = nodes.pop(0)

        nodes.append((c1 + c2, (v1, v2)))

    root = nodes[0][1]

    codes = {}

    def build_codes(node, code):
        if isinstance(node, int):
            codes[node] = code if code else '0'
        else:
            build_codes(node[0], code + '0')
            build_codes(node[1], code + '1')

    build_codes(root, '')

    bits = ''.join(codes[x] for x in data)

    padding = (8 - len(bits) % 8) % 8
    bits += '0' * padding

    compressed = bytes(
        int(bits[i:i + 8], 2)
        for i in range(0, len(bits), 8)
    )

    return compressed


def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    files = [
        "sample3.txt",
        "sample.bmp",
        "simple_circle.bmp",
        "simple.png",
        "small.log",
        "titanic-891.csv"
    ]

    print(
        f"{'Файл':<20} | "
        f"{'K LZW':^10} | "
        f"{'K Хаффман':^10} | "
        f"{'K общий':^10} | "
        f"{'H исходная':^12} | "
        f"{'H LZW':^10} | "
        f"{'H Хаффман':^12}"
    )

    print("-" * 105)

    for f in files:
        data, st = read(f)

        n_data = lzw_compress(data)

        decompressed = lzw_decompress(n_data)

        if decompressed != data:
            raise ValueError(f"Ошибка восстановления файла {f}")

        huff = huffman(freq_count(n_data), n_data)

        k_com = len(data) / len(n_data) if len(n_data) > 0 else 0
        k_huff = len(n_data) / len(huff) if len(huff) > 0 else 0
        k_total = len(data) / len(huff) if len(huff) > 0 else 0

        H_or = entropy(freq_count(data))
        H_com = entropy(freq_count(n_data))
        H_huff = entropy(freq_count(huff))

        print(
            f"{f:<20} | "
            f"{k_com:^10.3f} | "
            f"{k_huff:^10.3f} | "
            f"{k_total:^10.3f} | "
            f"{H_or:^12.3f} | "
            f"{H_com:^10.3f} | "
            f"{H_huff:^12.3f}"
        )


if __name__ == "__main__":
    main()
