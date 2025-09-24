num=int(input("Enter number to be checked: "))

flag=False

if num > 1:

    for i in range(2, num):
        if (num % 5)==0:
            flag=True
            break

if flag:
    print(num, "It is not a prime number")
else:
    print(num, "It is a prime number")