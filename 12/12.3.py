import math
import os


def read(path):
    with open(path, "rb") as file:
        data = file.read()

    return data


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


def static_compress(data, vocab):
    ESC = 255
    token_to_code = {token: 128 + i for i, token in enumerate(vocab)}
    sorted_tokens = sorted(vocab, key=len, reverse=True)

    result = bytearray()
    i = 0

    while i < len(data):
        matched = False

        for token in sorted_tokens:
            if data.startswith(token, i):
                result.append(token_to_code[token])
                i += len(token)
                matched = True
                break

        if not matched:
            b = data[i]
            if b >= 128:
                result.append(ESC)
            result.append(b)
            i += 1

    return bytes(result)


def static_decompress(compressed, vocab):
    ESC = 255
    code_to_token = {128 + i: token for i, token in enumerate(vocab)}

    result = bytearray()
    i = 0

    while i < len(compressed):
        b = compressed[i]

        if b == ESC:
            i += 1
            result.append(compressed[i])
        elif b in code_to_token:
            result.extend(code_to_token[b])
        else:
            result.append(b)

        i += 1

    return bytes(result)


def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    files = [
        (
            "small.log",
            [
                b"images.webofknowledge.com:80/WOKRS520B4.1/javascript/",
                b"images.webofknowledge.com:80/WOKRS520B4.1/css/",
                b"apps.webofknowledge.com:80/",
                b"onlinelibrary.wiley.com:80/enhanced/static/",
                b"www.sciencedirect.com:80/science/",
                b"cdn.els-cdn.com:80/sd/",
                b" [20/Jan/2016:00:0",
                b" +0100] \"GET http://",
                b" +0100] \"POST http://",
                b" HTTP/1.1\" 200 ",
                b" HTTP/1.1\" 302 ",
                b"183.54.13.250 - DERON",
                b"4.59.108.161 - FREDA.MARQUARDT",
                b"29.116.66.193 - STANFORD.GLEICHNER"
            ]
        ),
        (
            "titanic-891.csv",
            [
                b",male,",
                b",female,",
                b",Southampton",
                b",Cherbourg",
                b",Queenstown",
                b"Mr. ",
                b"Mrs. ",
                b"Miss. ",
                b"Master. ",
                b",0,",
                b",1,"
            ]
        ),
        (
            os.path.basename(__file__),
            [
                b"    ",
                b"def ",
                b"return ",
                b"for ",
                b" in ",
                b"if ",
                b"else:",
                b"len(",
                b"range(",
                b"bytes(",
                b"bytearray()",
                b"result.append("
            ]
        )
    ]

    print(
        f"{'Файл':<20} | "
        f"{'K сжатия':^10} | "
        f"{'H исходная':^12} | "
        f"{'H сжатая':^10}"
    )

    print("-" * 62)

    for f, vocab in files:
        data = read(f)

        n_data = static_compress(data, vocab)

        decompressed = static_decompress(n_data, vocab)

        if decompressed != data:
            raise ValueError(f"Ошибка восстановления файла {f}")

        k_com = len(data) / len(n_data) if len(n_data) > 0 else 0

        H_or = entropy(freq_count(data))
        H_com = entropy(freq_count(n_data))

        print(
            f"{f:<20} | "
            f"{k_com:^10.3f} | "
            f"{H_or:^12.3f} | "
            f"{H_com:^10.3f}"
        )


if __name__ == "__main__":
    main()