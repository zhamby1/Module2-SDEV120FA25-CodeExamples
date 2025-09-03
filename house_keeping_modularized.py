#we can make our function a little bit more reusable if we use local variables parameters
#inside the () we can declare all the data we need for our function to run and they will grab them from the outside
def housekeeping_calculation(number_of_bathrooms,bathroom_cost,number_of_other_rooms,other_rooms_cost):
    SERVICE_CHARGE = 40.00
    total_bathroom_cost = number_of_bathrooms * bathroom_cost
    total_other_room_cost = number_of_other_rooms * other_rooms_cost
    overall_total = SERVICE_CHARGE + total_bathroom_cost + total_other_room_cost
    return overall_total #this will return the result into another variable we can use

def print_total(overall_cost):
    print(overall_cost)

bathroom_cost = 15.00
other_rooms_cost = 10.00


number_of_bathrooms = int(input("Please enter the number of bathrooms you want cleaned "))

number_of_other_rooms = int(input("Please enter the number of other rooms you want cleaned "))

overall_total = housekeeping_calculation(number_of_bathrooms, bathroom_cost, number_of_other_rooms,other_rooms_cost)

print_total(overall_total)






