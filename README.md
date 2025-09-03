# Module 2 - Data Types and Constants

## Constants

Constants are named values (variables for now) that do not change throughout a program

The difference between this and a variable is that a variable can change

```
my_number = 10

// constants are not always a features of a programming language..they are differentiated by all capital letters

MY_NUMBER = 40  //SHOULD NOT CHANGE
```

Constants values should not change..some programming languages do not have constants or cannot prevent constant values from being changed.  Instead constants become a naming convention.

Why should you use constants or even bother with the capital letters?

The biggest reason is to prevent what is known as magic numbers

Magic numbers are just raw values that have not been given context

Sales tax is a good example of this.  We can add sales tax as a value (like 6% being 0.06), and that value does not change.

```
total = 80.00
SALES_TAX = 0.06
total_with_tax = total + (total * SALES_TAX)
```

When declaring a variable or constant we do not always have to give it value..in python we usually do 

```
x
string name
```

Often, we initialize (declare a variable with a value) variables so that they start with a beginning value

```
x = 10
TAX = 0.06
```

# Data Types

All data in programming have types.  What I mean by types is that variables must hold certain 'types' of data.

There are a couple of data types we will worry about in this class

- integers (int) - whole numbers
- floats - decimal numbers
- strings - text
- boolean (bool) - True or False

Some languages employ type safety or are called strongly typed languages.  This means that you must declare the data type before naming variables

```
int x = 10  //integer
float y = 10.6  // float
string name = "Zach"  // string
```

This becomes really important when talking inputs.  Inputs are EXPECTED values that we do not know about yet.

In strongly typed lanaguages, types help us prevent the user from giving us something we do not want

```
//YOU MUST GIVE ME A NUMBER VALUE THAT IS A WHOLE NUMBER OR YOU WILL GET AN ERROR
int x = input 
```

## Inputs

Inputs are special cases when it comes to type safety and data types.  In most weakly typed languages (where you do not declare the variables type) we have to work around inputs.  This is because most inputs in many languages come in as a string.

```
first_number = input  - this number comes in as a string
```

When we are working with pseudocode or flowcharting, this isn't a problem because we can assume the values we get are the correct type.

However, when working in an actual language, it is important because strings cannot be used with arithmetic.

Thus, we have to convert the type of data from our inputs into the correct data type.

Often times langauges have a built-in function or action that lets use convert data from one type to another

Lets look at the Python example below. Python has a couple of functions that allow us to convert from one type to another

- int() - converts data to an integer
- float() - converts data to a float

This is an example of Python converting a string to an integer

```python
first_number = "10"
second_number = "11.5"

#functions use parenthesis to declare an action
#the data inside the () is what the function converts

first_number_converted = int(first_number)
second_number_converted = float(second_number)

total = first_number_converted + second_number_converted

print(total)
```

This example seems silly at first because you would not assign a string and then convert it.  You would just assign an actual numerical data type.  Where this comes into play is the input() function

- Input() - Takes in input from the user.  In between the () you can type in a prompt that will show to the user.

So, what we need to do, is take the data we get with input and convert it to the correct type.  This can be done in two steps or one.  This is because python can chain functions together

```python
#mainly the only time we worry about conversion is using inputs
first_number = float(input("Please give me a number"))

second_number = float(input("Please give me another number"))

#you do not have to convert the result of two values as python will do that automatically
total = first_number + second_number
print(total)
```
