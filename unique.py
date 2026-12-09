def first_unique_char(s: str) -> str:
  counts = {}

  # Pass 1: Count frequency of each character
  for char in s:
    counts[char] = counts.get(char, 0) + 1

  # Pass 2: Find the first character with a count of 1
  for char in s:
    if counts[char] == 1:
      return char

  return "None"


print(first_unique_char("swiss"))  # Output: w
