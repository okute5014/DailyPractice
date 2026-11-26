#CharDict.py
#write a program that accept a string from the user and counts how many times each character is present in the string.
str1=input("Enter a string: ")
char_dict={}
for char in str1:
    if char in char_dict:
        char_dict[char]+=1
    else:
        char_dict[char]=1
print("Character count in the given string:")
for char, count in char_dict.items():
    print(f"'{char}': {count}")
