#when using inputs we need to be aware of types
#int - whole number    float - decimal number   string - text
#we need to convert when using inputs because they come in as strings
#int() - converts to int
#float() - converts to float
#input() - takes in input along with a prompt

first_number = float(input("Please give me your first number "))
second_number = float(input("Please give me your second number"))

total = first_number + second_number
print(total)