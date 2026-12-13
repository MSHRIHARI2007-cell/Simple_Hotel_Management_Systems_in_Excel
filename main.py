#Header
from cfonts import render

#import datas from Hotel_Details
import Hotel_Details 

#import Datas from Customer_Details
import Customer_Details 

#Import Data from Room Details
import Room_Details 

#Import Data from Booking Details
import Booking_Details 

#Import data from Payment Details
import Payment_Details

#import Workbook
from openpyxl import Workbook

#You need to check their file locations and available functions
#(Hotel_Details.__file__) -> Checks WHERE Python imported the module from.
#(dir(Hotel_Details)) -> Checks WHAT is available inside the module.

# Check Hotel Details 
print(Hotel_Details.__file__)
print(dir(Hotel_Details))

# Check Customer Details 
print(Customer_Details.__file__)
print(dir(Customer_Details))

# Check Room Details 
print(Room_Details.__file__)
print(dir(Room_Details))

# Check Booking Details 
print(Booking_Details.__file__)
print(dir(Booking_Details))

# Check Payment Details
print(Payment_Details.__file__)
print(dir(Payment_Details))

#create workbook
wb = Workbook()
ws = wb.active
ws.title = "Hotel_Details"

#create the worksheet
wb.create_sheet("Room_Details")
wb.create_sheet("Customer_Details")
wb.create_sheet("Booking_Details")
wb.create_sheet("Payment_Details")

#Access the worksheets
Hotel_ws = wb["Hotel_Details"]
Room_ws = wb["Room_Details"]
Customer_ws = wb["Customer_Details"]
Booking_ws = wb["Booking_Details"]
Payment_ws = wb["Payment_Details"]

#Start the main function
print("\n"+"-"*50)
Header = render("WELCOME TO OUR HOTEL !",font = "chrome")
print(Header)
print("\n"+"-"*50)


while True:
    print("\n 1.Hotel Detail's")
    print("\n 2.Customer Detail's")
    print("\n 3.Room Detail's")
    print("\n 4.Booking Detail's")
    print("\n 5.Payment Detail's")
    print("\n 6.You May Exit !")

    choice  = int(input("Enter your choice: "))

    if choice == 1:
        Hotel_Details.get_hotel_details()
        print("\n"+"-"*25)
        print("       Hotel Detail's")
        print("\n"+"-"*25)

        for records in Hotel_Details.Hotel_Details:
            for key, value in records.items():
                print(key, value)
            Hotel_ws.append(list(records.values()))

    elif choice == 2:
        Customer_Details.get_customer_details()
        print("\n"+"-"*25)
        print("        Customer Detail's")
        print("\n"+"-"*25)
    
        for records in Customer_Details.Customer_Details:
            for key, value in records.items():
                print(key, value)
            Customer_ws.append(list(records.values()))

    elif choice == 3:
        Room_Details.get_room_details()
        print("\n"+"-"*25)
        print("       Room Detail's")
        print("\n"+"-"*25)
    
        for records in Room_Details.Room_Details:
            for key, value in records.items():
                print(key, value)
            Room_ws.append(list(records.values()))

    elif choice == 4:
        Booking_Details.get_booking_details()
        print("\n"+"-"*25)
        print("       Booking Detail's")
        print("\n"+"-"*25)
    
        for records in  Booking_Details.Booking_Details:
            for key, value in records.items():
                print(key, value)
            Booking_ws.append(list(records.values()))

    elif choice == 5:
        Payment_Details.get_payment_details()
        print("\n"+"-"*25)
        print("        Payment Detail's")
        print("\n"+"-"*25)
    
        for records in Payment_Details.Payment_Details:
            for key, value in records.items():
                print(key, value)
            Payment_ws.append(list(records.values()))

    elif choice == 6:
        print("Thanks for comming ! You may Go !")
        break
 
    else:
        print("Invalid choice you been choosed ! Sorry!")

#Returns only the values in the cell for that "Hotel_ws.append(list(records.values()))""

#save it
wb.save("Hotel Mangement System.xlsx")
print("Excel File Created Successfully !")
