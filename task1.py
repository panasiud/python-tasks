
def count_even_odd(n):
    ## Goal
    #Write a program that asks the user for a whole number n, then counts how many even numbers and how many odd numbers there are from 1 to n (inclusive).
    even = 0
    odd = 0
    for i in range(1, n+1):
        if i % 2 == 0:
            even += 1
        else:
            odd += 1
    return even, odd


n = 10
even, odd = count_even_odd(n)
print(f"Even: {even}\nOdd: {odd}")

