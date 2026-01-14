# Challenge

# Fix the code to print the number of letters in the name input by the user
# print("Number of letters in your name: " + len(input("Enter your name: ")))

print("Number of letters in your name: " + str(len(input("Enter your name: "))))

# str wraps the len() output to convert it to string for concatenation with other strings because len() returns an integer so we need to convert it to string using str() function.
# the code is excuted from the innermost function to the outermost function. 
# First, input() takes user input,
# then len() calculates the length of that input, 
# and finally str() converts that length to a string for concatenation with the rest of the print statement.



# Alternative way to write the code
name = input("Enter your name: ") 
name_length = len(name) # Convert str to int length
print("Number of letters in your name: " + str(name_length)) # Convert int to str



'''
name = input("Enter your name: ")
name_length = len(name) 

print(type("Number of letters in your name: ") #str
print(type(name_length)) #int
CAN NOT concatenate 'str' and 'int', Must wrap name_length with str() to convert it to string

'''