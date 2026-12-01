fruit_Set = {"apple", "banana", "cherry"}
print(fruit_Set)  # Output: {'apple', 'banana', 'cherry'}
print(len(fruit_Set))  # Output: 3
fruit_Set.add("orange")
fruit_Set.remove("banana")
print(fruit_Set)  # Output: {'apple', 'cherry', 'orange'}


person = {
    "name": "John",
    "age": 30,
    "city": "New York"
}
print(person["name"])  # Output: John
print(type(person))  # Output: <class 'dict'>
print(len(person))  # Output: 3
person["age"] = 31
print(person.get("age"))  # Output: 31
print(person.keys())  # Output: dict_keys(['name', 'age', 'city'])
print(person.values())  # Output: dict_values(['John', 31, 'New York'])
print(person.items())  # Output: dict_items([('name', 'John'), ('age', 31), ('city', 'New York')])