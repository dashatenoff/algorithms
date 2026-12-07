import sys

def read(cmd):
    s = set()
    i = 0

    while i < len(cmd):
        op = cmd[i]
        i += 1

        st = i
        while i < len(cmd) and cmd[i].isdigit():
            i += 1

        val = int(cmd[st:i])

        if op == "a":
            s.add(val)
            print(f"{val} добавлен")

        elif op == "r":
            if val in s:
                s.remove(val)
                print(f"{val} удален")
            else:
                print(f"{val} не найден")

        elif op == "c":
            if val in s:
                print(f"{val} найден")
            else:
                print(f"{val} не найден")

def main():
    if len(sys.argv) == 2 and sys.argv[1] == "console":
        cmd = input()
    elif len(sys.argv) == 3 and sys.argv[1] == "file":
        with open(sys.argv[2], "r") as f:
            cmd = f.read().strip()

    read(cmd)

if __name__ == "__main__":
    main()

