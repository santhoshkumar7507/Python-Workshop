# Given a number, count how many times each digit from 0 to 9 appears without converting the number into a string.

n = 1223456758

for i in range(10):
    count = 0
    temp = n

    while temp > 0:
        digit = temp % 10
        if digit == i:
            count = count + 1

        temp = temp // 10
    print(i,":",count)
        