#program for accepts a string from the user and displays all duplicate characters along with their frequency.
#DupChar.py
s=input("Enter a string to find duplicate characters and their frequency:")
dict={}
for char in s:
    if char in dict:
        dict[char]+=1
    else:
        dict[char]=1
print("Duplicate characters and their frequency:")
for char, count in dict.items():
    if count > 1:
        print(f"{char}: {count}")
