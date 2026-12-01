# if else

x = 10
y = 5

if x > y:
    print("x is greater than y")
else:
    print("x is not greater than y")

    # logical operators

if x > y and x != 0:
    print("x is greater than y and x is not zero")

elif x > y or x == 0:
    print("x is greater than y or x is zero")

    # membership operators

if x in [1, 2, 3, 4, 5]:
    print("x is in the list")
else:
    print("x is not in the list")

    # identity operators

if x is y:
    print("x is y")
else:
    print("x is not y")