my_list=[]
# Adding elements to the list
my_list.append("10")
my_list.append("20")
my_list.append("30")
my_list.append("40")

my_list.insert(1, "15")  # Inserting an element at index 1

#print("My List:", my_list)  # Output: ['10', '15', '20', '30', '40']
#extending the list with another list
my_list.extend(["50", "60", "70"])

#print("Extended My List:", my_list)  # Output: ['10', '15', '20', '30', '40', '50', '60', '70']

#removing an element the last element
my_list.pop()  # Removes the last element

#print( my_list)  # Output: ['10', '15', '20', '30', '40', '50', '60']

#sort the list in ascending order
my_list.sort()  # Sorts the list in ascending order
print("Sorted My List:", my_list)

#sort the list in descending order
#my_list.sort(reverse=True)  # Sorts the list in descending order

print(f"the index of 30 is:", my_list.index("30"))  # Prints the index of "30" in my_list

