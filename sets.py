# A set is a collection which is unordered and unindexed. 
# In Python sets are written with curly brackets like so:

thisset = {"one", "two", "three", "four", "five"} # Simple set; same data types
print(thisset)

thisset2 = {"one", 2, "three", 4, "five"} # Set with different data types
print(thisset2)

thisset3 = set() # Empty set; must use set() to create an empty set, not {}
user_input = input("Enter a value to add to the set: ".split(","))
thisset3.update([user_input]) # Adding user input to the set
print(thisset3)
