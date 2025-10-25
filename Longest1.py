num1 = int(input("Enter number: "))

binary = bin(num1)[2:]

count = 0
max_count = 0

for bit in binary:
    if bit == '1':
        count += 1
        max_count = max(max_count, count)
    else:
        count = 0

print("Binary representation of the number is:", binary)
print("The length of the longest consective count of 1s is:", max_count)
