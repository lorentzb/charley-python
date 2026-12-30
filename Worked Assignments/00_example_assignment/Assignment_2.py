TXT: str = 'Hello World, my name is Charley'

first_two: str = (TXT[:2])
last_two: str = (TXT[-2:])
combined: str = (first_two + last_two)

print(combined)
