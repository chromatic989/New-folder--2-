def numob(n):
    #count variable set as 0
    count = 0

    while (n):
        count += 1
        n >>= 1

    return count


num = int(input("Enter your number:"))
print("total bits:",numob(num))