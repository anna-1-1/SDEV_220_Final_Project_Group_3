
#Customer Class definition
class Customer():
    def __init__(self, customerID, firstName, lastName, phoneNum, email, address):
        self.customerID = customerID
        self.firstName = firstName
        self.lastName = lastName
        self.phoneNum = phoneNum
        self.email = email
        self.address = address

#Main menu options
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

#Customer managemnet options
def customerManagementMenu():
    print("Please choose an option from the following menu.")
    print("0. Add new customer.")
    print("1. Search for existing customers.")
    print("2. Update customer information.")
    print("999. Quit menu.")

    customerChoice = int(input("Which option would you like? "))

    return customerChoice

#Estimate management options
def estimateManagementMenu():
    print("Please choose an option from the following menu.")
    print("0. Create painting estimates")
    print("1. Calculate labor costs")
    print("2. Calculate material costs")
    print("3. Calculate total project costs")
    print("999. Quit menu")

    estimateChoice = int(input("Which option would you like? "))

    return estimateChoice

#add new customers function
def addNewCustomer(customerCount):
    firstNameInput = input("What is the customer's first name? ")
    lastNameInput = input("What is the customer's last name? ")
    phoneNumInput = int(input("What is the customer's phone number?"))
    emailInput = input("What is the customer's email address? ")
    addressInput = input("What is the customer's address? ")
    customerIDInput = customerCount

    newCustomer = Customer(customerIDInput, firstNameInput, lastNameInput, phoneNumInput, emailInput, addressInput)
    customerList.append(newCustomer)

    


#main program loop
customerCount = 1000 #used for customerID
customerList = [] #holds customers
while True:
    choice = mainMenu()
    match choice:
        case 0:
            customerChoice = customerManagementMenu()
            match customerChoice:
                case 0:
                    addNewCustomer(customerCount)
                    customerCount += 1
                case 1:
                    pass
                case 2: 
                    pass
                case 999:
                    break
                case _:
                    print("Error")
        case 1:
            estimateChoice = estimateManagementMenu()
            match estimateChoice:
                case 0:
                    pass
                case 1:
                    pass
                case 2:
                    pass
                case 3:
                    pass
                case 999:
                    break
                case _:
                    print("Error")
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