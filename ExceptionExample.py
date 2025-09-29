# Raising an exception

# If the value below is lower than 200, an exception is raised (and the program stops)

fundsAvailable = 210

if fundsAvailable < 200 :
    raise ValueError("This is an exception!")

# Raising an exception is a way for a program to communicate, to
# other parts of the program (not a human) that an anomaly occurred
# (the exception also contains a text message that gets printed in
# the console when the exception is raised, but it is not so important)

# Use of exception is helpful when working with operations that may fail

done = False
while (not done):
    try:
        stringValue = input("Insert an integer value: ");
        intValue = int(stringValue)
        print("Entered the integer number %d" % intValue)
        done = True
    except ValueError:
        print("The value that has been entered is not an integer")
