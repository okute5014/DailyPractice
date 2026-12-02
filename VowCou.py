#program for accepts a string from the user and counts the total number of vowels and consonants.
#VowCou.py
s=input("Enter a string to count vowels and consonants:")
vowels=0
consonants=0
for char in s:
    if char.isalpha():
        if char.lower() in 'aeiou':
            vowels+=1
        else:
            consonants+=1
print(f"Total number of vowels: {vowels}")
print(f"Total number of consonants: {consonants}")