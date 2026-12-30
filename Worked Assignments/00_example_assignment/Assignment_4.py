# Write a Python program to remove the characters which have odd index values of a given string.

odd_txt: str = 'Hello World!!'
result: str = ''

for num in range(len(odd_txt)):
    if num % 2 == 0:
        result += odd_txt[num]

print(result)
