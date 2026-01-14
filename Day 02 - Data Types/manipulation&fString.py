# Number Manipulation and F-Strings

score = 0

score += 1 + 1  # Increment score by 1
# score -1 # Decrement score by 1
# score *= 2  # Double the score 
# score /= 2  # Halve the score
print(score)


# F-Strings (Formatted String Literals)
print("Your score is: " +str(score)) # Without f-string
print(f"Your score is: {score}")  # With f-string

score = 0 
height = 2.7
is_winning = True

print(f"Your score is : {score}, Your height is : {height}, You are winning is {is_winning}")
