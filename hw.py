# Take input from user
num = input("Enter a number: ")

count = 0
i = 0

# Loop through each character
while i < len(num):
    if num.isdigit():   # check if character is a digit
        count += 1
    i += 1

print("Total digits entered:", count)