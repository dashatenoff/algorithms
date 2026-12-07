import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import math
import struct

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

def compression_ratio(freq, codes):
    original_size = sum(freq.values()) * 8

    compressed_size = 0
    for x, count in freq.items():
        compressed_size += count * len(codes[x])

    return original_size / compressed_size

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

def gen_hash_bytes(n):
    data = bytearray()
    i = 1

    while len(data) < n:
        x = str(i).encode('utf-8')
        h = hashlib.sha256(x).digest()

        data.extend(h)
        i += 1

    return bytes(data[:n])

def gen_aes_bytes(n):
    key = b'0123456789abcdef'
    nonce = b'abcdef0123456789'

    cipher = Cipher(
        algorithms.AES(key),
        modes.CTR(nonce)
    )

    encryptor = cipher.encryptor()

    data = encryptor.update(bytes(n)) + encryptor.finalize()

    return data


def gen_rc4_bytes(n):
    key = b'0123456789abcdef'
    S = list(range(256))

    j = 0
    for i in range(256):
        j = (j + S[i] + key[i % len(key)]) % 256
        S[i], S[j] = S[j], S[i]

    data = bytearray()
    i = 0
    j = 0

    for _ in range(n):
        i = (i + 1) % 256
        j = (j + S[i]) % 256

        S[i], S[j] = S[j], S[i]

        t = (S[i] + S[j]) % 256
        data.append(S[t])

    return bytes(data)

def main():
    M = 256
    N = 256
    n = M * N

    generators = {
        "SHA-256": gen_hash_bytes,
        "AES-CTR": gen_aes_bytes,
        "RC4": gen_rc4_bytes
    }

    header = create_gray_header(M, N)

    print(f"{'Генератор':<12} {'Энтропия':<15} {'Коэфф. сжатия':<18}")
    print("-" * 48)

    for name, generator in generators.items():
        data = generator(n)

        with open(f"{name}.bmp", "wb") as f:
            f.write(header)
            f.write(data)

        freq = freq_count(data)
        H = entropy(freq)
        codes = huffman(freq)
        K = compression_ratio(freq, codes)

        print(f"{name:<12} {H:<15.6f} {K:<18.6f}")


if __name__ == "__main__":
    main()