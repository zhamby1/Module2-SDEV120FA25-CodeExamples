#constants in python are just variables with capital letters
#there are not 'types' that are constant types in python
#we just use constants to prevent magic numbers
#if your text or assignment says to use a constant, make sure to use capital letters

item1 = 10.00
item2 = 15.00
SALES_TAX = 0.06

total = item1 + item2
total_tax = total * SALES_TAX
total_with_tax = total + total_tax

print("Your total excluding tax is", total)
print("Your total with tax is", total_with_tax)