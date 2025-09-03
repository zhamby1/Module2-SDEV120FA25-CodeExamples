#we need to design the following program:
#a house cleaning service charges $40.00 as an initial charge for cleaning a house
#for each bathroom they clean the charge is $15.00 and for all other rooms it is $10.00
#create a program that charges the intial charge, and asks the user for the rooms they want clean.  Find the total amount charged


#######INPUT##################
#service charge is a constant..always $40.00
SERVICE_CHARGE = 40.00

#we then create variables for charges on the rooms
bathroom_cost = 15.00
other_rooms_cost = 10.00

#figure out how many rooms of each the customer wants cleaned
#rooms are whole numbers because we cannot clean half a bathroom
number_of_bathrooms = int(input("Please enter the number of bathrooms you want cleaned "))

number_of_other_rooms = int(input("Please enter the number of other rooms you want cleaned "))

###INPUT##############################


####Processing########################
total_bathroom_cost = number_of_bathrooms * bathroom_cost
total_other_room_cost = number_of_other_rooms * other_rooms_cost
overall_total = SERVICE_CHARGE + total_bathroom_cost + total_other_room_cost
####PROCESSING#########################

#####OUTPUT#######
print("Your total cost is", overall_total)
####OUTPUT########