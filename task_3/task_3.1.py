def count_local_maxima(arr: list[int]) -> int:
  n = len(arr)
  if n < 3:
    return 0

  count = 0
  for i in range(1, n - 1):
    if arr[i] > arr[i - 1] and arr[i] > arr[i + 1]:
      count += 1
  return count


def main() -> None:
  data = list(map(int, input().split()))
  print(count_local_maxima(data))


if __name__ == "__main__":
  main()