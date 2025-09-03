#variables in python are declared by saying variable name = value
#python is weakly typed, so we do not have to declare the data type (unless we are talking about inputs) of the values we are using

x = 7
y = 9
sum = x + y

#just like the IPO process in flowcharts and pseudocode we have built in actions (functions) that can perform certain things that we want our program to do
#for now (we will get into function in more detail later) functions are actions that due something
#functions use () to let you know it is a function versus if it is a variable
# x = 7 - variable
# myfunction() - function

#one built-in function we use is called the print() function
#it prints data to the screen or shows the user data
#what you put in between the () is what will be displayed
#variables/data put in the () is called an argument
#this is like the output action in flowcharting or pseudocode
print(x)
print(y)
print(sum)
print("Hello")


#another function we will use is the input function.  This is like the input action in pseduo and flowcharts
#the argument the input function uses is a prompt with "" around it
#a prompt is a message to the user giving them instruction on what the program is needing to run ie give me a number value to add
#an input function must have a variable to return the input data into 

#example 
# my_name = input("Give me your name")

first_name = input("Give me your first name ")
print(first_name)

# the issue with inputs is that they come in as strings
# which means that we have to convert (parse) from a string to another numeric data type if I want to convert the value to a calculable value

# There are two other fuctions that can convert input data that we will worry about
# int() = converts data to integer
# float() = converts data to float

# examples

# add two numbers together from input..these are whole numbers
first_number = int(input("Give me your first number "))
second_number = int(input("Give me your second number "))
mysum = first_number + second_number
print(mysum)

# floats work the same way..they just use decimals
# take two items and give me the total value

item1 = float(input("Give me your first items amount "))
item2 = float(input("Give me your second items amount "))
total = item1 + item2
print(total)