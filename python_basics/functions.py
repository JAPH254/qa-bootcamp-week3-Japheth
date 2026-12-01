def sayHello(name="Job"):
    print(f"Hello, {name}!")

sayHello("Alice")  # Output: Hello, Alice!
sayHello()  # Output: Hello, Job!

# return values

def getSum(num1, num2):
    total = num1 + num2
    return total

result = getSum(5, 10)
print(result)  # Output: 15

# lambda functions

getSum = lambda num1, num2: num1 + num2
result = getSum(5, 10)
print(result)  # Output: 15

