def find_max(a: float, b: float, c: float):
    return max(a, b, c)


print(find_max(10, 25, 15))

def reverse_string(text: str):
    return text[::-1]

original = "Hello, World!"
reversed_text = reverse_string(original)
print(reversed_text)