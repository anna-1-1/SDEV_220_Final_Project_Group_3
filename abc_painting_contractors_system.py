
#Customer Class definition
class Customer():
    def __init__(self, customerID, firstName, lastName, phoneNum, email, address):
        self.customerID = customerID
        self.firstName = firstName
        self.lastName = lastName
        self.phoneNum = phoneNum
        self.email = email
        self.address = address

def mainMenu():
    print("Please choose an option from the following menu:")
    print("0. Customer Managemnet Menu")
    print("1. Estimate Management Menu")
    print("2. Job Scheduling Menu")
    print("3. Materials Tracking Menu")
    print("4. Invoice Generation Menu")
    print("5. Generate Reports Menu")
    print("999. Quit")

    mainMenuChoice = int(input("Which option would you like? "))

    return mainMenuChoice



def customerManagementMenu():
    print("Please choose an option from the following menu.")
    print("0. Add new customer.")
    print("1. Search for existing customers.")
    print("2. Update customer information.")
    print("999. Quit menu.")

    customerChoice = int(input("Which option would you like? "))

    return customerChoice


while True:
    choice = mainMenu()
    match choice:
        case 0:
            customerManagementMenu()
        case 1:
            pass
        case 2:
            pass
        case 3:
            pass
        case 4:
            pass
        case 5:
            pass
        case 999:
            break
        case _:
            print("Error")