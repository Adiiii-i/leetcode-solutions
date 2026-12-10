# Tuples  (https://www.hackerrank.com/challenges/python-tuples/problem)

def tuple_hash(t):
    mask = (1 << 64) - 1
    x = 0x345678
    mult = 1000003
    length = len(t)
    for elem in t:
        length -= 1
        y = -2 if elem == -1 else elem
        x = ((x ^ (y & mask)) * mult) & mask
        mult = (mult + 82520 + length + length) & mask
    x = (x + 97531) & mask
    if x >= (1 << 63):
        x -= 1 << 64
    if x == -1:
        x = -2
    return x


if __name__ == '__main__':
    n = int(input())
    t = tuple(map(int, input().split()))
    print(tuple_hash(t))
