#program for accepts list of integer from the user and removes duplicate elements while preserving their original order.
#DupDupList.py
n=int(input("Enter the number of elements in the list:"))
print("-"*30)
lst=[]
for i in range(n):
    elem=int(input(f"Enter element {i+1}:"))
    lst.append(elem)
print("Original list:", lst)
unique_lst=[]
for item in lst:
    if item not in unique_lst:
        unique_lst.append(item)
print("-"*30)
print("List after removing duplicates:", unique_lst)