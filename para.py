def is_valid_brackets(s: str) -> bool:
  stack = []
  mapping = {")": "(", "}": "{", "]": "["}

  for char in s:
    if char in mapping:
      # Pop the top element if stack isn't empty, else use a dummy value
      top_element = stack.pop() if stack else "#"
      if mapping[char] != top_element:
        return False
    else:
      stack.append(char)

  # Valid only if all opening brackets were matched and popped
  return not stack


print(is_valid_brackets("{[()]}"))  # Output: True
print(is_valid_brackets("{[(])}"))  # Output: False
