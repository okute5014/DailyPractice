#program for accepts a string from the user and displays all duplicate characters along with their frequency.
#DupChar.py
s=input("Enter a string to find duplicate characters and their frequency:")
char_dict={}
for char in s:
    if char in char_dict:
        char_dict[char]+=1
    else:
        char_dict[char]=1
print("Duplicate characters and their frequency:")
for char, count in char_dict.items():
    if count > 1:
        print(f"{char}: {count}")
