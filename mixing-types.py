#you can mix types when you are performing a calculation that results in a different type
#in python, the most exact type will be the default when calculating other types to get a result

number1 = int(input("Give me number 1 "))
number2 = int(input("Give me number 2 "))

result = number1 / number2

print(result)

#you can make sure that a result ends up in the same data type as your calculation..you just may lose data

#integer division - numbers after decimal point are dropped
result_int = number1 // number2
print(result_int)

#if you want to find out the remainder of two values that are divided..you can use the modulus or modulo operator (%)
x = 10
y = 3
remainder = x % y
print(remainder)

#this is really useful for things like calendar or clock math where you have a different number system than decimal (base 10)