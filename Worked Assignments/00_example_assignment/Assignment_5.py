#1. Write a Python script to sort (ascending and descending) a dictionary by value
scores = {"charley": 5,
               "lorry": 15,
               "kenzie": 10,
               "brian": 20}
ascending = sorted(scores.values())

print("ascending:"); print(ascending)

descending = sorted(scores.values(), reverse=True)

print("descending:"); print(descending)

#2. Write a Python script to check if a given key already exists in a dictionary.
invintory = {"Ford": 2,
             "BMW": 7,
             "Honda": 5,
             "Porche": 19}
if "Ford" in invintory:
    print("This key exists")
else:
    print("This key doesn't exist")

#3. Write a Python script to merge two Python dictionaries
scores = {"charley": 5,
               "lorry": 15,
               "kenzie": 10,
               "brian": 20}

invintory = {"Ford": 2,
             "BMW": 7,
             "Honda": 5,
             "Porche": 19}
scores.update(invintory)
print(scores)

#4. Write a Python program to add an item in a tuple.
tup1 = ('soccer', 'baseball', 'tennis')
tup2 = ('swimming',)
tup3 = (tup1 + tup2)

print("tup1:", tup1)
print("tup2:", tup2)
print("When we add tup2 and tup1, we get tup3:", tup3)

#5. Write a Python program to create a tuple with different data types
multi_tup = ('year', 2026, True)
print(multi_tup)

#6. Write a Python program to sum all the items in a list
list1= [1, 2, 3, 4, 5]
x = sum(list1)
print(x)

#7. Write a Python program to get the largest number from a list.
list2 = [12, 5, 8, 2, 40, 9, 17]
y = max(list2)
print(y)

#8. Write a Python program to add member(s) in a set.
set1 = {"car", "truck", "plane"}
set1.add("bike")
print(set1)

#9. Write a Python program to reverse the order of the items in the array
list3 = ["a", "b", "c", "d"]
list4 = sorted(list3, reverse=True)
print(list4)

#10. Write a Python program to create an array of 5 integers and display the array items. Access individual element through indexes.
list5 = [1, 2, 3, 4, 5]
print("Individual elements through indexes:")
print("Index 0:", list5[0])
print("Index 1:", list5[1])
print("Index 2:", list5[2])
print("Index 3", list5[3])
print("Index 4", list5[4])