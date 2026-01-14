#Input Variables

#Create Variables
name = "Jack"
print(name)
print(len(name))

#Take User Input and Store in Variables
animal = input("What is your favorite animal? ") #takes user input and stores it in the variable 'animal'
color = input("What is your favorite color? ") #takes user input and stores it in
print("I've never seen a " + color + " " + animal + "!") 


#Print Length of Variables
print(len(animal))
print(len(color))

#Print Data Type
print(type(name))  # Prints the data type of the variable 'name'
print(type(animal))  # Prints the data type of the variable 'animal'

'''Alternative way to get length of input directly: 
print(len(input("What is your name?")))
'''
username = input("Enter your username: ")
length = len(username) #convert str to int length
print(username)