def count_unique_digits(num):
    digits = set()

    while num != 0:
        digit = num % 10
        digits.add(digit)
        num = num // 10

    return len(digits)


num = int(input("Enter a number: "))

result = count_unique_digits(num)

print("Number of unique digits:", result)