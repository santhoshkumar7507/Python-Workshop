n = 14245

result = False
temp = n
while temp > 0:
    digit = temp % 10

    count = 0

    val = n
    while val > 0:
        num = val % 10

        if digit == num:
            count = count + 1
        val = val // 10

    if count > 1:
        print(digit)
        result = True
        break
    temp = temp // 10
if result == False:
    print("Not continue number")