#BOOKING DETAILS

Booking_Details = []

def get_booking_details():
    Booking_id = int(input("Booking ID: "))
    Booking_date = input("Booking Date: ")
    Check_in_date = input("Check In Date: ")
    Check_out_date = input("Check Out Date: ")
    Number_of_days = int(input("Number of Days: "))
    Number_of_guests = int(input("Number of Guests:"))
    Selected_room = int(input("Selected Room: "))
    Booking_status = input("Booking Status: ")


    Booking_Records = {
        "BOOKING ID : ":Booking_id,
        "BOOKING DATE : ":Booking_date,
        "CHECK IN DATE : ":Check_in_date,
        "CHECK OUT DATE : ":Check_out_date,
        "NUMBER OF DAYS : ":Number_of_days,
        "NUMBER OF GUESTS : ":Number_of_guests,
        "SELECTED ROOM : ":Selected_room,
        "BOOKING STATUS : ":Booking_status
    }

    Booking_Details.append(Booking_Records)
    return Booking_Details