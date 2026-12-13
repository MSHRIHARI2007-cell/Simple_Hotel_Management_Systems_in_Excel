#Customer Details

Customer_Details = []

def get_customer_details():
    Customer_ID = int(input("Customer's ID: "))
    Customer_Name = input("Customer's Name: ")
    Customer_Age = int(input("Customer's_Age: "))
    Customer_Gender = input("Custmer's_Gender: ")
    Customer_Phone = int(input("Customer_Phone: "))
    Customer_Email = input("Customer_Email: ")
    Customer_Address = input("Customer_Address: ")
    Customer_ID_Proof = int(input("Customer_ID_Proof: "))

    Customer_Record = {

        "ID : ":Customer_ID,
        "CUSTOMER'S NAME : ":Customer_Name,
        "CUSTOMER'S AGE : ":Customer_Age,
        "CUSTOMER'S GENDER :":Customer_Gender,
        "CUSTOMER'S PHONE : ":Customer_Phone,
        "CUSTOMER'S EMAIL : ":Customer_Email,
        "CUSTOMER'S ADDRESS : ":Customer_Address,
        "CUSTOMERS ID PROOF : ":Customer_ID_Proof


    }

    Customer_Details.append(Customer_Record)
    return Customer_Details