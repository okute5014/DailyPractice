#Program for accept positive integer and calculat the sum of all digits.
#SumDig.py
n=int(input("Enter a positive integer num:"))
if n <= 0:
    print("Please enter a positive integer.")
else:
    sum=0
    while(n>0):
        dig=n%10
        sum+=dig
        n=n//10
    print("The sum of all digits is:",sum)