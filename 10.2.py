import struct
import random
import math
import matplotlib.pylab as plt

def freq_count(data):
    freq = {}
    for x in data:
        freq[x] = freq.get(x, 0) + 1
    return freq

def entropy(freq):
    total = sum(freq.values())

    if total == 0:
        return 0

    H = 0
    for c in freq.values():
        p = c / total
        H -= p * math.log2(p)

    return H

def huffman(freq):
    nodes = [(c, v) for v, c in freq.items()]

    if not nodes:
        return {}

    while len(nodes) > 1:
        nodes.sort(key=lambda x: x[0])

        c1, v1 = nodes.pop(0)
        c2, v2 = nodes.pop(0)

        nodes.append((c1 + c2, (v1, v2)))

    root = nodes[0][1]

    codes = {}

    def build(node, code=""):
        if isinstance(node, tuple):
            l = node[0]
            r = node[1]
            build(l, code + "0")
            build(r, code + "1")
        else:
            codes[node] = code if code else "0"

    build(root)

    return codes

def encoded_length(data):
    freq = freq_count(data)
    huf = huffman(freq)
    length = 0

    for x in freq:
        length += freq[x] * len(huf[x])

    return length

def read(path):
    with open(path, "rb") as file:
        data = bytearray(file.read())

    pixel_offset = struct.unpack("<I", data[10:14])[0]
    start = data[:pixel_offset]
    data = data[pixel_offset:]
    return list(data), start

def replace(data, n, step):
    new_data = []
    for x in data:
        if random.random() < step / 100:
            bits = format(x, '08b')
            new_bit = ''.join(str(random.randint(0,1)) for _ in range(n))
            bits = bits[:-n] + new_bit
            new_data.append(int(bits, 2))
        else:
            bits = format(x, '08b')
            new_data.append(int(bits, 2))
    return new_data

def conv(path, n, step):
    data, st = read(path)
    new_data = replace(data, n, step)
    with open(f"new_image_{n}.bmp", "wb") as f:
        f.write(st)
        f.write(bytes(new_data))
    return new_data

def main():
    res = []

    for st in range(0, 101, 5):
        data = conv("simple_circle.bmp", 1, st)

        compressed = encoded_length(data)
        coefficient = len(data) * 8 / compressed

        print(f"Заполнение: {st}%, коэффициент: {coefficient:.4f}")
        res.append([st, coefficient])

    x = [item[0] for item in res]
    y = [item[1] for item in res]

    plt.plot(x, y, marker="o")
    plt.xlabel("Степень заполненности, %")
    plt.ylabel("Коэффициент сжатия")
    plt.show()

if __name__ == "__main__":
    main()
