'''
writing a code to print the multiplication table of numbers from 2 to 12 times
write a code to print the multiplication table  from 2 to 12 times
'''
print("Welcome to the multiplication table generator! Please enter a number to generate its multiplication table.")

for table in range(2, 13):
    print(f"\nMultiplication Table of {table}")
# what the code above does is it generates the multiplication table for numbers from 2 to 12.
#the code below generates the multiplication table for each number in the range of 2 to 12, 
# and prints it in a formatted way.
    for multiplier in range(1, 13):
        print(f"{table} x {multiplier} = {table * multiplier}")


'''inputting a number whose multiplication table is to be generated'''

# number = int(input("Enter a number: "))


'''
the range of the multiplication table is from 1 to 12
the i in the for loop represents the multiplier which ranges from 1 to 12
'''

# for i in range(1, 13):
    # print(f"{number} x {i} = {number * i}")

#the print function is used to display the multiplication table in a formatted way,
#  where {number} is the number entered by the user 
# and {i} is the multiplier.
#  The result of the multiplication is calculated and displayed as well.