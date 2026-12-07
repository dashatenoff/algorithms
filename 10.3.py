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

def read(path):
    with open(path, "rb") as file:
        data = bytearray(file.read())

    width = struct.unpack("<i", data[18:22])[0]
    height = struct.unpack("<i", data[22:26])[0]
    pixel_offset = struct.unpack("<I", data[10:14])[0]
    start = data[:pixel_offset]
    data = data[pixel_offset:]
    return list(data), start, width, height

def replace(data, bit, step):
    new_data = []
    for x in data:
        if random.random() < step / 100:
            bits = format(x, '08b')
            new_bit = ''.join(str(random.randint(0,1)) for _ in range(bit))
            bits = bits[:-bit] + new_bit
            new_data.append(int(bits, 2))
        else:
            bits = format(x, '08b')
            new_data.append(int(bits, 2))
    return new_data

def conv(path, bit, step):
    data, start, width, height = read(path)
    new_data = replace(data, bit, step)
    with open(f"new_image_{bit}.bmp", "wb") as f:
        f.write(start)
        f.write(bytes(new_data))
    return new_data

def main():
    res = []

    path = "simple_circle.bmp"
    data, _, M, N = read(path)

    print(f"Размер изображения: {M} × {N}")
    print(f"Количество пиксельных байтов: {len(data)}")

    random.seed(42)

    for bit in range(1, 9):
        for step in range(0, 101, 20):
            new_data = replace(data, bit, step)

            en = entropy(freq_count(new_data))
            fill = bit * step / 8

            res.append([fill, step, bit, en])

    res.sort(key=lambda x: x[0])

    print("-" * 75)
    print(f"{'Заполнение, %':<17}{'Замена байтов, %':<20}"
          f"{'Битов на байт':<17}{'Энтропия':<15}")
    print("-" * 75)

    for fill, step, bit, en in res:
        print(f"{fill:<17.2f}{step:<20}{bit:<17}{en:<15.4f}")

    print("-" * 75)

    x = [item[0] for item in res]
    y = [item[3] for item in res]

    plt.figure(figsize=(10, 5))
    plt.scatter(x, y)
    plt.xlabel("Степень заполненности, %")
    plt.ylabel("Энтропия, бит/байт")
    plt.title(f"Зависимость энтропии от заполненности ({M} × {N})")
    plt.xlim(0, 100)
    plt.ylim(0, 8.2)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
