# Define a global variable, outside any function

alwaysVisible = 7

def main():
    print("This is the main entry point of the program")
    #myFunction()
    x = 5  # Not visible outside the block / function
    global alwaysVisible
    alwaysVisible = 3

#def myFunction():
#    print("This is another function")

main()

# print(x) # Error, variable not visible here

# Use of function range to create a container of integer values from 1 to 10

sum = 0
for i in range(11) :
	square = i * i
	sum = sum + square
	print(square, sum)


