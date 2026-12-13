#Hotel_Details
Hotel_Details = []

def get_hotel_details():
    Hotel_Name  = input("Hotel's Name: ")
    Hotel_Location = input("Hotel's Location: ")
    Hotel_Contact = int(input("Hotel's Phone Number: "))
    Hotel_Email = input("Hotel's Email: ")
    Hotel_Rating = float(input("Hotel's Rating: "))
    Hotel_Address = input("Hotel's Address: ")

    Hotel_Record = {

            "NAME: ": Hotel_Name,
            "HOTEL'S LOCATION : ": Hotel_Location,
            "CONTACTS : ": Hotel_Contact,
            "HOTEL'S EMAIL : ": Hotel_Email,
            "RATING'S : ":Hotel_Rating,
            "HOTEL'S ADDRESS : ":Hotel_Address
    }

    Hotel_Details.append(Hotel_Record)
    return get_hotel_details
