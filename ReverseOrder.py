number = int(input("Enter the number"))

count = 0
temp = number

while(temp):
    temp//=10
    count += 1

print("Number of digits: ", count)