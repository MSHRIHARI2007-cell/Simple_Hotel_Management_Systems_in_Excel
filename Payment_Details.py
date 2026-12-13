#PAYMENT_DETAILS

Payment_Details = []

def get_payment_details():

    Payment_id = int(input("Payement_ID: "))
    Room_charge = int(input("Room Charge: "))
    Food_charge = int(input("Food Charge: "))
    Service_charge = int(input("Service Charge: "))
    Tax_amount = int(input("Tax Amount: "))
    Discount_amount = int(input("Discount Amount: ")) 
    Total_amount = (Room_charge + Food_charge + Service_charge + Tax_amount + Discount_amount)
    Paid_amount = int(input("Paid Amount: "))
    Balance_amount = Total_amount - Paid_amount

    Payment_methods = ["Cash", "UPI", "Card"]

    Payment_Records = {

        "PAYMENT ID : ":Payment_id,
        "ROOM CHARGE : ":Room_charge,
        "FOOD CHARGE : ":Food_charge,
        "SERVICE CHARGE : ":Service_charge,
        "TAX AMOUNT : ":Tax_amount,
        "DISCOUNT AMOUNT : ":Discount_amount,
        "TOTAL AMOUNT : ":Total_amount,
        "PAID AMOUNT : ":Paid_amount,
        "BALENCE AMOUNT : ":Balance_amount,
        "PAYMENT METHODS : ":",".join(Payment_methods)
    }

    Payment_Details.append(Payment_Records)
    return Payment_Details