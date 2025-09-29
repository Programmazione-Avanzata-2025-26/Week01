# Demonostration of other data structures, e.g., a dictionary

contacts = {  "Maria" : "+3901178646",
              "Andrea" : "+39335675431",
              "Stefano" : "+3501659786"
}

# Print keys and values (accessing the dictionary with keys)
for key in contacts:
    print(key, contacts[key])

# With items(), a tuple can be obatined for each item, then its fields accessed with []

for item in contacts.items():
    print(item[0])

# Keys in a dictionary are stored in order of insertion (from Python 3.6),
# though then can be sorted differently if needed

for key in sorted(contacts) :
   print(key, contacts[key])

