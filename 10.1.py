import struct
import random

def read(path):
    with open(path, "rb") as file:
        data = bytearray(file.read())

    pixel_offset = struct.unpack("<I", data[10:14])[0]
    start = data[:pixel_offset]
    data = data[pixel_offset:]
    return list(data), start

def replace(data, n):
    new_data = []
    for x in data:
        bits = format(x, '08b')
        new_bit = ''.join(str(random.randint(0,1)) for _ in range(n))
        bits = new_bit + bits[n:]
        new_data.append(int(bits, 2))
    return new_data

def conv(path, n):
    data, st = read(path)
    new_data = replace(data, n)
    with open(f"new_image_{n}.bmp", "wb") as f:
        f.write(st)
        f.write(bytes(new_data))

def main():
    for n in range(1, 9):
        conv("sample.bmp", n)

if __name__ == "__main__":
    main()
