"""Nghiên cứu so sánh bảng địa chỉ mở (dò tuyến tính) và chaining."""
import random


def hash_plate(plate, size):
    h = 0
    for i in range(len(plate)):
        h = h * 31 + ord(plate[i])
    return h % size


def test_linear(keys, size):
    table = [None] * size
    for i in range(len(keys)):
        key = keys[i]
        idx = hash_plate(key, size)
        while table[idx] is not None:
            idx = (idx + 1) % size
        table[idx] = key

    total_probes = 0
    for i in range(len(keys)):
        key = keys[i]
        idx = hash_plate(key, size)
        probes = 1
        while table[idx] != key:
            idx = (idx + 1) % size
            probes = probes + 1
        total_probes = total_probes + probes
    return total_probes / len(keys)


def test_chaining(keys, size):
    buckets = [[] for i in range(size)]
    for i in range(len(keys)):
        key = keys[i]
        idx = hash_plate(key, size)
        buckets[idx].append(key)

    total_probes = 0
    for i in range(len(keys)):
        key = keys[i]
        idx = hash_plate(key, size)
        bucket = buckets[idx]
        for j in range(len(bucket)):
            total_probes = total_probes + 1
            if bucket[j] == key:
                break
    return total_probes / len(keys)


def main():
    size = 10007
    rng = random.Random(20)
    all_keys = []
    seen = set()
    while len(all_keys) < size:
        plate = f"{rng.randint(10, 99)}A{rng.randint(10000, 99999)}"
        if plate not in seen:
            seen.add(plate)
            all_keys.append(plate)

    for alpha in [0.5, 0.75, 0.9, 0.99]:
        n = int(size * alpha)
        keys = all_keys[:n]
        avg_linear = test_linear(keys, size)
        avg_chain = test_chaining(keys, size)
        print("Hệ số tải:", alpha, "| n =", n, "| Dò tuyến tính:", round(avg_linear, 2), "| Chaining:", round(avg_chain, 2))


if __name__ == "__main__":
    main()
