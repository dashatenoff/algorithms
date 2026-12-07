import random
import struct

def gen_bits(n, p):
    data = []
    for i in range(n):
        res = []
        for j in range(8):
            if random.random() < p:
                res.append(1)
            else: 
                res.append(0)
        res = ''.join(map(str, res))
        data.append(int(res, 2))
            
    return bytes(data)

def gen_bits_3(n, p):
    data = []

    for i in range(n):
        res = []

        for k in range(3):
            ch = []
            for j in range(8):
                if random.random() < p:
                    ch.append(1)
                else: 
                    ch.append(0)

            ch = ''.join(map(str, ch))
            res.append(int(ch, 2))

        data.append(res)
    bmp_data = bytes(x for pixel in data for x in pixel)
            
    return bmp_data


def create_gray_header(M, N):
    row_size = (M + 3) // 4 * 4
    image_size = row_size * N
    offset = 1078
    file_size = offset + image_size

    header = struct.pack(
        '<2sIHHI',
        b'BM', file_size, 0, 0, offset
    )

    info = struct.pack(
        '<IiiHHIIiiII',
        40, M, N, 1, 8, 0,
        image_size, 2835, 2835, 256, 256
    )

    palette = bytearray()
    for i in range(256):
        palette.extend([i, i, i, 0])

    return header + info + palette

def create_color_header(M, N):
    row_size = (M * 3 + 3) // 4 * 4
    image_size = row_size * N
    offset = 54
    file_size = offset + image_size

    return struct.pack(
        '<2sIHHI',
        b'BM', file_size, 0, 0, offset
    ) + struct.pack(
        '<IiiHHIIiiII',
        40, M, N, 1, 24, 0,
        image_size, 2835, 2835, 0, 0
    )

def main():
    M = 256
    N = 256

    for p in [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]:

        gray_header = create_gray_header(M, N)
        gray_data = gen_bits(M * N, p)

        with open(f"gray_{p}.bmp", "wb") as f:
            f.write(gray_header)
            f.write(gray_data)

        color_header = create_color_header(M, N)
        color_data = gen_bits_3(M * N, p)

        with open(f"color_{p}.bmp", "wb") as f:
            f.write(color_header)
            f.write(color_data)


if __name__ == "__main__":
    main()