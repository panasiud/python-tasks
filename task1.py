## Goal
#Write a program that asks the user for a whole number n, then counts how many even numbers and how many odd numbers there are from 1 to n (inclusive).

n = int(input("enter a whole number: "))
print("Input value is: ", n)
even = 0
odd = 0
for i in range(n):
    #print(i+1)
    if (i+1) % 2 == 0:
        even += 1
    else:
        odd +=1
print(f"Even: {even}\nOdd: {odd}")