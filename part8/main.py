x = 10
y = x

print(f"x = {x}, type = {type(x)}, id = {id(x)}")
print(f"y = {y}, type = {type(y)}, id = {id(y)}")
print(f"Same object? {id(x) == id(y)}")
print(f"Same object? {x is y}")