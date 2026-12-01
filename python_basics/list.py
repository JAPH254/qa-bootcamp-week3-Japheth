numbers = [1, 2, 3, 4, 5]

fruits = ["apple", "banana", "cherry"]

print(fruits[1])  # Output: banana
print(len(fruits))  # Output: 3
fruits.append("orange")
print(fruits)  # Output: ['apple', 'banana', 'cherry', '
fruits.remove("banana")
print(fruits)  # Output: ['apple', 'cherry', 'orange']
fruits.insert(1, "kiwi")
print(fruits)  # Output: ['apple', 'kiwi', 'cherry',
print(fruits.pop())  # Output: orange
print (fruits.index("kiwi"))  # Output: 1
print(fruits.count("apple"))  # Output: 1
print(sorted(fruits))  # Output: ['apple', 'cherry', 'kiwi']
print(fruits.reverse())  # Output: ['kiwi', 'cherry', 'apple']