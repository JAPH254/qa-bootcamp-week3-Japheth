name = "Brad"
age = 37

print (f"my name is {name} and I am {age} years old")
print('my name is {name} and I am {age} years old'.format(name=name, age=age))

s = "hello world"

print(s.capitalize())
print(s.upper())
print(s.lower())
print(s.swapcase())
print(s.replace('world', 'everyone'))
sub = 'h'
print(s.count(sub))
print(s.startswith('hello'))
print(s.endswith('d'))
print(s.split())
print(s.find('r'))
print(s.isalnum())