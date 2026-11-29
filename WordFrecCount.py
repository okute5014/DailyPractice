#program for accepts a setence from the user and counts how many times each word occurs in the sentence.
#WordFrecCount.py
sent=input("Enter a sentence:")
word_list=sent.split()
word_dict={}
for word in word_list:
    if word in word_dict:
        word_dict[word]+=1
    else:
        word_dict[word]=1
print("Word frequency count in the given sentence:")
for word, count in word_dict.items():
    print(f"{word}: {count}")