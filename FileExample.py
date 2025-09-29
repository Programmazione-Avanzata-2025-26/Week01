from csv import reader

# Open a text file for reading

infile = open("input.txt", "r")

# Read all lines

#lines = infile.readlines()
#print(lines)

# Read one line at a time and print it

for line in infile :
    print(line, end="")

# Files shall be closed after use

infile.close()

# Reading a file and processing its lines by removing .,?!

input_file = open("input.txt", "r")
for line in input_file :
	word_list = line.split()
	for word in word_list :
		word = word.rstrip(".,?!")
		print(word)
input_file.close()

# Reading a CSV file using function reader() defined in module csv

input_file_cvs = open("inputcsv.txt", "r")
csvReader = reader(input_file_cvs)
for row in csvReader :
	print(row[0])

