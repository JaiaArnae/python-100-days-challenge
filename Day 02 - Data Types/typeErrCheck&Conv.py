# Type Error, Checking and Conversion


# TypeError:
# object of type 'int' has no len(), expected str, bytes, tuple, list, range or a collection (dictionary,set, frozen set)
# len() takes exactly one argument
#
# len(12345)



# Type Checking 
print(type(12345))  # int
print(type(3.14))   # float
print(type("Hello")) # str
print(type(True))   # bool




# Type Conversion
# Convert int to str 
print(int("123") + 456)  # 579
# Convert str to int
print(str(123) + "456")  # "123456"

# ValueError: invalid literal for int() with base 10: '123.45'
# print(int(float("123.45")) + 100)  # 223
# print(int("abc" + int("123")))  # Error: ValueError