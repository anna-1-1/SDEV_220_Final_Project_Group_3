#imports
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from datetime import date

#Customer Class definition
class Customer():
    def __init__(self, customerID, firstName, lastName, phoneNum, email, address):
        self.customerID = customerID
        self.firstName = firstName
        self.lastName = lastName
        self.phoneNum = phoneNum
        self.email = email
        self.address = address

# Invoice Class definition
class Invoice:
    def __init__(self, invoiceID, customerID, subtotal, taxRate):
        self.invoiceID = invoiceID
        self.customerID = customerID
        self.invoiceDate = date.today().isoformat()
        self.subtotal = subtotal
        self.taxRate = taxRate
        self.salesTax = calculateSalesTax(subtotal, taxRate)
        self.total = subtotal + self.salesTax
        self.paymentStatus = "Unpaid"

class Employee():
    def __init__(self, employeeID, firstName, lastName, phoneNum, position, payRate):
            self.employeeID = employeeID
            self.firstName = firstName
            self.lastName = lastName
            self.phoneNum = phoneNum
            self.position = position
            self.payRate = payRate

#Estimate Class definition
class Estimate():
    def __init__(self, estimateID, customerID, employeeList, numHours, materialList, taxRate):
        self.estimateID = estimateID
        self.customerID = customerID
        self.estimateDate = date.today().isoformat()
        self.laborCost = calculateLaborCosts(employeeList, numHours)
        self.materialCost = calculateMaterialCosts(materialList)
        subtotal = self.laborCost + self.materialCost
        self.salesTax = calculateSalesTax(subtotal, taxRate)
        self.totalCost = subtotal + self.salesTax

#calculate labor costs
def calculateLaborCosts(employeeList, numHours):
    laborCost = 0.0
    for employee in employeeList:
        laborCost += employee.payRate *numHours
    return laborCost

#TODO: make material have cost attribute
#calculate material costs
def calculateMaterialCosts(materialList):
    materialCost = 0.0
    for material in materialList:
        materialCost += material.cost * material.quantity
    return materialCost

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

    

# Calculate sales tax
def calculateSalesTax(subtotal, taxRate):
    subtotal = Decimal(str(subtotal))
    taxRate = Decimal(str(taxRate))

    if not subtotal.is_finite() or not taxRate.is_finite():
        raise ValueError("Invalid amount.")

    if subtotal < 0:
        raise ValueError("Project cost cannot be negative.")

    if not 0 <= taxRate <= 100:
        raise ValueError("Invalid sales tax rate.")

    salesTax = subtotal * taxRate / Decimal("100")

    return salesTax.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )


# Generate customer invoices
def generateCustomerInvoice(customerID, subtotal, taxRate):
    customer = None

    for existingCustomer in customerList:
        if existingCustomer.customerID == customerID:
            customer = existingCustomer
            break

    if customer is None:
        raise ValueError("Customer not found.")

    subtotal = Decimal(str(subtotal))
    taxRate = Decimal(str(taxRate))

    calculateSalesTax(subtotal, taxRate)

    subtotal = subtotal.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )

    invoiceID = 2000 + len(invoiceList)

    newInvoice = Invoice(
        invoiceID,
        customerID,
        subtotal,
        taxRate
    )

    invoiceList.append(newInvoice)

    return newInvoice



# Display customer invoice
def displayInvoice(invoice):
    customer = next(
        (c for c in customerList
         if c.customerID == invoice.customerID),
        None
    )

    if customer is None:
        raise ValueError("Customer not found.")

    invoiceText = (
        "ABC PAINTING CONTRACTORS\n"
        "CUSTOMER INVOICE\n"
        "--------------------------------\n"
        f"Invoice ID: {invoice.invoiceID}\n"
        f"Date: {invoice.invoiceDate}\n"
        f"Customer ID: {customer.customerID}\n"
        f"Customer: {customer.firstName} "
        f"{customer.lastName}\n"
        f"Phone: {customer.phoneNum}\n"
        f"Email: {customer.email}\n"
        f"Address: {customer.address}\n"
        "--------------------------------\n"
        f"Subtotal: ${invoice.subtotal:.2f}\n"
        f"Tax Rate: {invoice.taxRate}%\n"
        f"Sales Tax: ${invoice.salesTax:.2f}\n"
        f"Total: ${invoice.total:.2f}\n"
        f"Payment Status: {invoice.paymentStatus}\n"
        "--------------------------------"
    )

    return invoiceText



# Record payment status
def recordPaymentStatus(invoiceID, paymentStatus):
    validStatuses = (
        "Unpaid",
        "Paid",
        "Partially Paid"
    )

    if paymentStatus not in validStatuses:
        raise ValueError("Invalid payment status.")

    for invoice in invoiceList:
        if invoice.invoiceID == invoiceID:
            invoice.paymentStatus = paymentStatus
            return invoice

    raise ValueError("Invoice not found.")



# Invoice generation menu
def invoiceGenerationMenu():
    print("\nInvoice Generation Menu")
    print("0. Generate customer invoice")
    print("1. Calculate sales tax")
    print("2. Record payment status")
    print("3. View all invoices")
    print("999. Return to main menu")

    return input("Which option would you like? ")



# Handle invoice generation menu
def manageInvoices():
    while True:
        invoiceChoice = invoiceGenerationMenu()

        try:
            match invoiceChoice:

                case "0":
                    customerID = int(input(
                        "Enter customer ID: "
                    ))

                    subtotal = Decimal(input(
                        "Enter project cost: $"
                    ))

                    taxRate = Decimal(input(
                        "Enter sales tax rate (%): "
                    ))

                    invoice = generateCustomerInvoice(
                        customerID,
                        subtotal,
                        taxRate
                    )

                    print("\n" + displayInvoice(invoice))

                case "1":
                    subtotal = Decimal(input(
                        "Enter project cost: $"
                    ))

                    taxRate = Decimal(input(
                        "Enter sales tax rate (%): "
                    ))

                    calculateSalesTax(subtotal, taxRate)

                    subtotal = subtotal.quantize(
                        Decimal("0.01"),
                        rounding=ROUND_HALF_UP
                    )

                    salesTax = calculateSalesTax(
                        subtotal,
                        taxRate
                    )

                    print(f"Sales Tax: ${salesTax:.2f}")
                    print(f"Total: ${subtotal + salesTax:.2f}")

                case "2":
                    invoiceID = int(input(
                        "Enter invoice ID: "
                    ))

                    print("0. Unpaid")
                    print("1. Paid")
                    print("2. Partially Paid")

                    statusOptions = {
                        "0": "Unpaid",
                        "1": "Paid",
                        "2": "Partially Paid"
                    }

                    statusChoice = input(
                        "Select payment status: "
                    )

                    if statusChoice not in statusOptions:
                        raise ValueError("Invalid option.")

                    invoice = recordPaymentStatus(
                        invoiceID,
                        statusOptions[statusChoice]
                    )

                    print("Payment status updated.")
                    print(f"Status: {invoice.paymentStatus}")

                case "3":
                    if not invoiceList:
                        print("No invoices found.")

                    for invoice in invoiceList:
                        print("\n" + displayInvoice(invoice))

                case "999":
                    return

                case _:
                    print("Invalid option.")

        except (ValueError, InvalidOperation) as error:
            print(f"Error: {error}")



#main program loop
customerCount = 1000 #used for customerID
customerList = [] #holds customers
invoiceList = [] #holds invoices
if __name__ == "__main__":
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
                manageInvoices()
            case 5:
                pass
            case 999:
                break
            case _:
                print("Error")