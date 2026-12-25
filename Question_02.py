num = int(input("Enter a number: "))

count = 0

if num == 0:
    count = 1
else:
    num = abs(num)

    while num > 0:
        count = count + 1
        num = num // 10

print("Count of digits:", count)