import math

def freq_coun(name):
    freq = {}

    with open(name, encoding="utf-8") as f:
        text = f.read()

    for c in text:
        freq[c] = freq.get(c, 0) + 1

    return freq

def freq_coun_image(name):
    freq = {}

    with open(name, "rb") as f:
        text = f.read()

    for c in text:
        freq[c] = freq.get(c, 0) + 1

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

def shannon(freq):
    items = sorted(freq.items(), key=lambda x: x[1], reverse=True)

    codes = {}

    def build(items, code=""):
        if len(items) == 1:
            symbol = items[0][0]
            codes[symbol] = code if code else "0"
            return

        total = sum(count for symbol, count in items)

        left_sum = 0
        best_diff = float('inf')
        split = 1

        for i in range(1, len(items)):
            left_sum += items[i - 1][1]
            right_sum = total - left_sum

            diff = abs(left_sum - right_sum)

            if diff < best_diff:
                best_diff = diff
                split = i

        left = items[:split]
        right = items[split:]

        build(left, code + "0")
        build(right, code + "1")

    if not items:
        return {}

    build(items)

    return codes
        
def rle_encode(text):
    if not text:
        return []

    result = []
    count = 1

    for i in range(1, len(text)):
        if text[i] == text[i - 1]:
            count += 1
        else:
            result.append((text[i - 1], count))
            count = 1

    result.append((text[-1], count))
    return result

def encoded_length(freq, codes):
    length = 0

    for symbol, count in freq.items():
        length += count * len(codes[symbol])

    return length


def rle_length(data):
    encoded = rle_encode(data)
    return len(encoded) * 40


def main():
    files = [
        ("sample3.txt", False),
        ("repeat.txt", False),
        ("random.bin", True),
        ("simple_circle.bmp", True),
        ("simple.png", True),
        ("details.jpg", True),
        ("sky.jpg", True),
        ("sample.bmp", True),
    ]

    print(f"{'Файл':<22} {'Энтропия':<12} {'Хаффман':<15} "
          f"{'Шеннон-Фано':<15} {'RLE':<15}")

    print("-" * 85)

    for name, is_binary in files:
        if is_binary:
            with open(name, "rb") as f:
                data = f.read()
            freq = freq_coun_image(name)
        else:
            with open(name, encoding="utf-8") as f:
                data = f.read()
            freq = freq_coun(name)

        H = entropy(freq)

        huff = huffman(freq)
        shan = shannon(freq)

        huff_len = encoded_length(freq, huff)
        shan_len = encoded_length(freq, shan)
        rle_len = rle_length(data)

        print(f"{name:<22} {H:<12.4f} {huff_len:<15} "
              f"{shan_len:<15} {rle_len:<15}")


if __name__ == "__main__":
    main()