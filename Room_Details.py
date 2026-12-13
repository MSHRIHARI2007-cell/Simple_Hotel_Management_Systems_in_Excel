#Rooom Details

Room_Details =[]


def get_room_details():
    Room_number = int(input("Room Number: "))
    Room_price = int(input("Room Price: "))
    Room_capacity = int(input("Room Capacity: "))
    Room_status = input("Room Status: ")
    
    Room_types = ["Single", "Double", "Deluxe"]
    Room_status_list = ["Available", "Booked", "Maintenance"]

    Rooms_Record = {
        "ROOM NUMBER : ":Room_number,
        "ROOM PRICE : ":Room_price,
        "ROOM CAPACITY : ":Room_capacity,
        "ROOM STATUS : ":Room_status,
        "ROOM TYPE : ":",".join(Room_types),
        "ROOM STATUS LIST : ":",".join(Room_status_list)

    }

    Room_Details.append(Rooms_Record)
    return Room_Details