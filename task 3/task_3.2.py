def count_distinct_numbers(arr: list[int]) -> int:
  seen: set[int] = set(arr)
  return len(seen)


def main() -> None:
  data = list(map(int, input().split()))
  print(count_distinct_numbers(data))


if __name__ == "__main__":
  main()