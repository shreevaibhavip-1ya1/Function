def convert_number (decimal_num):

    binary_num = bin(decimal_num)
    octal_num = oct(decimal_num)
    hexadecimal_num = hex(decimal_num)

    print("Decimal Number =", decimal_num)
    print("Binary Number =", binary_num)
    print("Octal Number =", octal_num)
    print("Hexadecimal Number Number =", hexadecimal_num)


# Taking input from user
num = int(input("Enter a decimal number:"))

# Calling the function
convert_number(num)