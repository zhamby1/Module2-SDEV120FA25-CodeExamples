#Functions or modules can break code into recallable pieces
#we can take code, stick in a function with a name, and then use that name to call that set of code
#lets make a simple function that sings happy birthday

#to create a function in python we say def function_name():
#def means to define a function
#we then have to indent everything that we want to be a part of the function under it


def happy_birthday():
    print("Happy birthday to you")
    print("Happy birthday to you")
    print("Happy birthday dear person")
    print("Happy birthday to you")




#to call or use a function say its name with the ()
#make sure you are no longer indented under the defined function
happy_birthday()
happy_birthday()

#we can also use global variables and functions to do calculations

x = 6
y = 6

def add_number():
    total = x + y
    print(total)

add_number()