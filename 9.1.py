import math
import random
#вывод байтов 
#простая в пэинте

with open("random.bin", "wb") as f: 
    f.write(bytes(random.randint(0, 255) for _ in range(100000) ))

with open("repeat.txt", "w", encoding="utf-8") as f:
    f.write("A" * 100000)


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

def experiment(name, is_binary=False):
    if is_binary:
        freq = freq_coun_image(name)
    else:
        freq = freq_coun(name)

    H = entropy(freq)

    return {
        "name": name,
        "alphabet": len(freq),
        "entropy": H,
        "symbols": sorted(freq.keys())
    }


def main():
    files = [
        ("sample3.txt", False),
        ("repeat.txt", False),
        ("random.bin", True),
        ("sample.bmp", True),
        ("details.jpg", True),
        ("sky.jpg", True),
        ("Master-i-Margarita.pdf", True),
        ("simple.png", True),
        ("simple_circle.bmp", True)
    ]

    results = []

    for name, is_binary in files:
        results.append(experiment(name, is_binary))

    print(f"{'Файл':<18} {'Алфавит':<12} {'Энтропия':<12}")
    print("-" * 42)

    for res in results:
        print(f"{res['name']:<18} {res['alphabet']:<12} {res['entropy']:<12.4f}")

    input("tab")

    with open("sample.bmp", "rb") as f:
        f.seek(138)
        print(f.read(360))
        
        for i in range(30):
            
            pixel = f.read(3)
            print(pixel)

            print(list(pixel))


if __name__ == "__main__":
    main()

