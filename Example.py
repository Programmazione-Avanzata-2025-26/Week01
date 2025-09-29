# Importing function randint from module random
from random import randint

# Single line or multi-line comments with """, ''' or #

""" 
Comment on multiple lines
"""

# Comment on a single line

bottles = 10 # Definition of a variable and assignent of an integer value

# In C/C++, Java, ... one would tell also the type
# int bottles = 10;

# Possibly also separating definition and assignment
# int bottles
# bottles = 10

# In languages which require the type to be defined,
# variable type cannot be changed once defined

# In Python, type can be changed: the variable type
# is that of the value stored into it at that time

bottles = 5.5
bottles = "five and ' a half" # Can also be a string value

# Naming conventions, using _ or capitalized initials

num_of_bottles = 5
numOfBottles = 5

x = 9
y = 10

# Should there be instructions to be repeated/used frequently, like ...

# media = (x + y) / 2
# print(media)

# ... one may consider "factorizing" them, defining a function

# calcola_media() is a user-defined function that takes two parameters,
# and return the computed average of received values

def calcola_media(primo, secondo):
    # Instructions in the block are those to be executed when the function is invoked
    media = (primo + secondo) / 2
    return media


# Function is invoked by passing arguments, e.g., values 2 and 9,
# Parameters primo and secondo are initialized with those values

m = calcola_media(2, 9)
print(m) # Print the result stored in m into the console

print(calcola_media(8,17)) # Even in a single instruction, no need for m

# Invoking a function (in this case, imported from a module/library)

rand = randint(1, 6)
print(rand)

# Function print() can print different content

print("This is my\nsecond string!") # This is a string with a special newline character \n

# Operator + can be used on strings to concatenate them (overloaded operator)

firstName = "Mario"
lastName = "Rossi"
name = firstName + " " +lastName # "Mario Rossi"
print(name)

# Concatenation can be used to format ouput

k = 56.4
s = "Il valore di k e': " + str(k) # Concatenation works on strings, hence a conversion may be required
print(s)
l = len("World\n!") # Built-in function len() returns the string length
print(l)

# Other conversions functions besides str(), e.g., int(), float(), ...

var = "564.23"
otherVar = float(var) - 5 # Type conversion may be needed before performing a certain operation

name = "Harry"

# Characters of a string can be accessed using [index],
# with indexes groing from 0 to len()-1

print(name[0])

# Care is needed not to exceed string boundaries, otherwise error

# print(name[5])

# String content cannot actually changed, as strings are immutable
# When storing a new content in an existing string variable,
# a new variable is actually created

name = "Michael"

s = "A very long string"

# Operator [] can also be used to extract substrings [start : end ]

substring = s[0 : 8]
print(substring)

# On string variables it is possible to use the dot notation to
# access other functionalities (methods of an object, in OOP)

otherString = s.upper() #s.upper(s)
print(s)

# Function input() can be used to read from keyboard

# string = input("Insert an integer number:")
# integer = int(string)
# print(integer)

# Decision with if else elif

if x > 8:
    print("Entered value is larger than 8")
else:
    pass

# Iterations with while / for, e.g., to print numbers from 1 to 10

counter = 1 # Initializes the counter
while counter <= 10 : # Controls the counter (condition, if satisfied stay in the loop)
    print(counter)
    counter = counter + 1 # Updates the counter (otherwise, infinite loop may occur)

# Iterating on strings (as containers of characters)

stateName = "Virginia"
for i in range(0, len(stateName)) :
    letter = stateName[i]
    print(letter)

# Iterating on strings without using a counter, but
# getting one letter at a time from the container

otherStateName = "Alabama"
for letter in otherStateName:
    print(letter) # , end=""

# List, used as a container of strings

values = [ "abc", "def", "ghi" ]
print(values)

# Iterating on a list to print it as needed

for value in values:
    print(str(value)+str("-"), end="")




# Using tuples, to get index and value of list elements

for (i, element) in enumerate(values) :
	print(i, element)


