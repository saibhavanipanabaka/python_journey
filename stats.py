def summarize(numbers: list[float]) -> None:
    print("Min:", min(numbers))
    print("Max:", max(numbers))
    print("Average:", sum(numbers) / len(numbers))

summarize([4, 8, 15, 16, 23, 42])