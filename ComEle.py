#Write a program that accepts two lists of integers from the user and finds the common elements present in both lists.
list1 = [int(x) for x in input("Enter the first list of integers (space-separated): ").split()]
list2 = [int(x) for x in input("Enter the second list of integers (space-separated): ").split()]
common_elements = []
for x in list1:
    if x in list2 and x not in common_elements:
        common_elements.append(x)
print("Common elements:", common_elements)