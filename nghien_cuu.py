import random
import time


COUNT = 200_000


def measure(data):
    start = time.perf_counter()
    sorted(data)
    return time.perf_counter() - start


def main():
    rng = random.Random(17)

    shuffled = [rng.randrange(COUNT) for _ in range(COUNT)]
    ascending = list(range(COUNT))
    runs = []
    for _ in range(40):
        part = [rng.randrange(COUNT) for _ in range(5000)]
        runs.extend(sorted(part))

    cases = (
        ("Xáo trộn", shuffled),
        ("Đã xếp", ascending),
        ("40 đoạn đã xếp", runs),
    )
    for name, data in cases:
        samples = [measure(data) for _ in range(5)]
        print(f"{name}: trung bình {sum(samples) / len(samples):.6f}s "
              f"| các lần {', '.join(f'{value:.6f}' for value in samples)}")


if __name__ == "__main__":
    main()
