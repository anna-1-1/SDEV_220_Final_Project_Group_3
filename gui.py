
import tkinter as tk
from tkinter import ttk, messagebox
import abc_painting_contractors_system as system
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

# Main application window
root = tk.Tk()
root.title("ABC Painting Contractors System")
root.geometry("1100x700")
root.minsize(900, 600)
root.configure(bg="#F4F6F9")


# Header
header = tk.Frame(root, bg="#20364E", height=90)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="ABC Painting Contractors",
    font=("Arial", 24, "bold"),
    bg="#20364E",
    fg="white"
).pack(pady=(15, 0))

tk.Label(
    header,
    text="Business Management System",
    font=("Arial", 12),
    bg="#20364E",
    fg="white"
).pack()


# Main container
mainFrame = tk.Frame(root, bg="#F4F6F9")
mainFrame.pack(fill="both", expand=True)


# Sidebar
sidebar = tk.Frame(
    mainFrame,
    bg="#293F56",
    width=230
)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)


# Content area
contentFrame = tk.Frame(
    mainFrame,
    bg="#F4F6F9"
)
contentFrame.pack(
    side="right",
    fill="both",
    expand=True
)


# Clear current page
def clearContent():
    for widget in contentFrame.winfo_children():
        widget.destroy()


# Dashboard
def showDashboard():
    clearContent()

    tk.Label(
        contentFrame,
        text="Dashboard",
        font=("Arial", 24, "bold"),
        bg="#F4F6F9",
        fg="#20364E"
    ).pack(pady=30)

    tk.Label(
        contentFrame,
        text="Welcome to ABC Painting Contractors",
        font=("Arial", 14),
        bg="#F4F6F9"
    ).pack(pady=10)

    tk.Label(
        contentFrame,
        text=f"Total Customers: {len(system.customerList)}",
        font=("Arial", 16),
        bg="#F4F6F9"
    ).pack(pady=15)

    tk.Label(
        contentFrame,
        text=f"Total Invoices: {len(system.invoiceList)}",
        font=("Arial", 16),
        bg="#F4F6F9"
    ).pack(pady=15)


# Customer Management page
def showCustomers():
    clearContent()

    tk.Label(
        contentFrame,
        text="Customer Management",
        font=("Arial", 22, "bold"),
        bg="#F4F6F9",
        fg="#20364E"
    ).pack(pady=20)

    formFrame = ttk.LabelFrame(
        contentFrame,
        text="Add New Customer",
        padding=15
    )
    formFrame.pack(fill="x", padx=20, pady=10)

    fields = [
        "First Name",
        "Last Name",
        "Phone Number",
        "Email",
        "Address"
    ]

    entries = {}

    for index, field in enumerate(fields):
        ttk.Label(
            formFrame,
            text=field
        ).grid(
            row=index,
            column=0,
            padx=10,
            pady=5,
            sticky="w"
        )

        entry = ttk.Entry(formFrame, width=40)
        entry.grid(
            row=index,
            column=1,
            padx=10,
            pady=5
        )

        entries[field] = entry


    # Add customer
    def saveCustomer():
        firstName = entries["First Name"].get().strip()
        lastName = entries["Last Name"].get().strip()
        phoneNum = entries["Phone Number"].get().strip()
        email = entries["Email"].get().strip()
        address = entries["Address"].get().strip()

        if not all([
            firstName,
            lastName,
            phoneNum,
            email,
            address
        ]):
            messagebox.showerror(
                "Error",
                "Please complete all fields."
            )
            return

        if not phoneNum.isdigit():
            messagebox.showerror(
                "Error",
                "Please enter a valid phone number."
            )
            return

        customer = system.Customer(
            system.customerCount,
            firstName,
            lastName,
            int(phoneNum),
            email,
            address
        )

        system.customerList.append(customer)
        system.customerCount += 1

        messagebox.showinfo(
            "Success",
            "Customer added successfully."
        )

        showCustomers()


    ttk.Button(
        formFrame,
        text="Add Customer",
        command=saveCustomer
    ).grid(
        row=5,
        column=1,
        pady=10
    )


    # Customer table
    tableFrame = ttk.LabelFrame(
        contentFrame,
        text="Customer List",
        padding=10
    )
    tableFrame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=15
    )

    columns = (
        "ID",
        "First Name",
        "Last Name",
        "Phone",
        "Email",
        "Address"
    )

    customerTable = ttk.Treeview(
        tableFrame,
        columns=columns,
        show="headings"
    )

    for column in columns:
        customerTable.heading(column, text=column)
        customerTable.column(column, width=100)

    customerTable.column("ID", width=55)
    customerTable.column("Email", width=150)
    customerTable.column("Address", width=150)

    scrollbar = ttk.Scrollbar(
        tableFrame,
        orient="vertical",
        command=customerTable.yview
    )

    customerTable.configure(
        yscrollcommand=scrollbar.set
    )

    scrollbar.pack(side="right", fill="y")

    customerTable.pack(
        fill="both",
        expand=True
    )

    for customer in system.customerList:
        customerTable.insert(
            "",
            "end",
            values=(
                customer.customerID,
                customer.firstName,
                customer.lastName,
                customer.phoneNum,
                customer.email,
                customer.address
            )
        )


# Invoice Generation page
def showInvoices():
    clearContent()

    tk.Label(
        contentFrame,
        text="Invoice Generation",
        font=("Arial", 22, "bold"),
        bg="#F4F6F9",
        fg="#20364E"
    ).pack(pady=20)

    formFrame = ttk.LabelFrame(
        contentFrame,
        text="Generate Customer Invoice",
        padding=15
    )
    formFrame.pack(fill="x", padx=20, pady=10)

    # Customer selection
    ttk.Label(
        formFrame,
        text="Customer:"
    ).grid(row=0, column=0, padx=10, pady=5, sticky="w")

    customerOptions = [
        f"{c.customerID} - {c.firstName} {c.lastName}"
        for c in system.customerList
    ]

    customerBox = ttk.Combobox(
        formFrame,
        values=customerOptions,
        state="readonly",
        width=35
    )
    customerBox.grid(row=0, column=1, padx=10, pady=5)

    if customerOptions:
        customerBox.current(0)

    # Project cost
    ttk.Label(
        formFrame,
        text="Project Cost ($):"
    ).grid(row=1, column=0, padx=10, pady=5, sticky="w")

    costEntry = ttk.Entry(formFrame, width=38)
    costEntry.grid(row=1, column=1, padx=10, pady=5)

    # Sales tax rate
    ttk.Label(
        formFrame,
        text="Sales Tax Rate (%):"
    ).grid(row=2, column=0, padx=10, pady=5, sticky="w")

    taxEntry = ttk.Entry(formFrame, width=38)
    taxEntry.grid(row=2, column=1, padx=10, pady=5)
    taxEntry.insert(0, "7")

    # Calculation results
    taxResult = tk.StringVar(value="Sales Tax: $0.00")
    totalResult = tk.StringVar(value="Total: $0.00")

    ttk.Label(
        formFrame,
        textvariable=taxResult
    ).grid(row=3, column=1, pady=5)

    ttk.Label(
        formFrame,
        textvariable=totalResult,
        font=("Arial", 12, "bold")
    ).grid(row=4, column=1, pady=5)

    # Calculate sales tax
    def calculateTax():
        try:
            subtotal = Decimal(costEntry.get())
            taxRate = Decimal(taxEntry.get())

            system.calculateSalesTax(subtotal, taxRate)

            subtotal = subtotal.quantize(
                Decimal("0.01"),
                rounding=ROUND_HALF_UP
            )

            salesTax = system.calculateSalesTax(
                subtotal,
                taxRate
            )

            total = subtotal + salesTax

            taxResult.set(f"Sales Tax: ${salesTax:.2f}")
            totalResult.set(f"Total: ${total:.2f}")

        except (ValueError, InvalidOperation) as error:
            messagebox.showerror("Error", str(error))

    # Generate customer invoice
    def createInvoice():
        try:
            if not customerBox.get():
                raise ValueError("Please select a customer.")

            customerID = int(
                customerBox.get().split(" - ")[0]
            )

            subtotal = Decimal(costEntry.get())
            taxRate = Decimal(taxEntry.get())

            invoice = system.generateCustomerInvoice(
                customerID,
                subtotal,
                taxRate
            )

            messagebox.showinfo(
                "Invoice Created",
                system.displayInvoice(invoice)
            )

            showInvoices()

        except (ValueError, InvalidOperation) as error:
            messagebox.showerror("Error", str(error))

    # Invoice buttons
    buttonFrame = ttk.Frame(formFrame)
    buttonFrame.grid(row=5, column=0, columnspan=2, pady=10)

    ttk.Button(
        buttonFrame,
        text="Calculate Sales Tax",
        command=calculateTax
    ).pack(side="left", padx=5)

    ttk.Button(
        buttonFrame,
        text="Generate Invoice",
        command=createInvoice
    ).pack(side="left", padx=5)

    # Invoice table
    tableFrame = ttk.LabelFrame(
        contentFrame,
        text="Invoice List",
        padding=10
    )
    tableFrame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )

    columns = (
        "Invoice ID",
        "Customer ID",
        "Subtotal",
        "Sales Tax",
        "Total",
        "Status"
    )

    invoiceTable = ttk.Treeview(
        tableFrame,
        columns=columns,
        show="headings",
        height=5
    )

    for column in columns:
        invoiceTable.heading(column, text=column)
        invoiceTable.column(column, width=100)

    invoiceTable.pack(fill="both", expand=True)

    for invoice in system.invoiceList:
        invoiceTable.insert(
            "",
            "end",
            values=(
                invoice.invoiceID,
                invoice.customerID,
                f"${invoice.subtotal:.2f}",
                f"${invoice.salesTax:.2f}",
                f"${invoice.total:.2f}",
                invoice.paymentStatus
            )
        )

    # Payment status controls
    paymentFrame = ttk.Frame(tableFrame)
    paymentFrame.pack(fill="x", pady=10)

    ttk.Label(
        paymentFrame,
        text="Payment Status:"
    ).pack(side="left", padx=5)

    statusBox = ttk.Combobox(
        paymentFrame,
        values=("Unpaid", "Paid", "Partially Paid"),
        state="readonly",
        width=15
    )
    statusBox.pack(side="left", padx=5)
    statusBox.current(0)

    # Update payment status
    def updateStatus():
        selected = invoiceTable.selection()

        if not selected:
            messagebox.showerror(
                "Error",
                "Please select an invoice."
            )
            return

        try:
            invoiceID = int(
                invoiceTable.item(selected[0])["values"][0]
            )

            system.recordPaymentStatus(
                invoiceID,
                statusBox.get()
            )

            messagebox.showinfo(
                "Success",
                "Payment status updated."
            )

            showInvoices()

        except ValueError as error:
            messagebox.showerror("Error", str(error))

    ttk.Button(
        paymentFrame,
        text="Update Status",
        command=updateStatus
    ).pack(side="left", padx=5)

    # View selected invoice
    def viewInvoice():
        selected = invoiceTable.selection()

        if not selected:
            messagebox.showerror(
                "Error",
                "Please select an invoice."
            )
            return

        invoiceID = int(
            invoiceTable.item(selected[0])["values"][0]
        )

        for invoice in system.invoiceList:
            if invoice.invoiceID == invoiceID:
                messagebox.showinfo(
                    "Customer Invoice",
                    system.displayInvoice(invoice)
                )
                return

    ttk.Button(
        paymentFrame,
        text="View Invoice",
        command=viewInvoice
    ).pack(side="left", padx=5)




# Placeholder for other pages
def showPage(pageName):
    clearContent()

    tk.Label(
        contentFrame,
        text=pageName,
        font=("Arial", 22, "bold"),
        bg="#F4F6F9",
        fg="#20364E"
    ).pack(pady=30)

    tk.Label(
        contentFrame,
        text="This section is under development.",
        font=("Arial", 12),
        bg="#F4F6F9"
    ).pack(pady=10)


# Navigation options
menuOptions = {
    "Dashboard": showDashboard,
    "Customer Management": showCustomers,
    "Estimate Management": lambda: showPage(
        "Estimate Management"
    ),
    "Job Scheduling": lambda: showPage(
        "Job Scheduling"
    ),
    "Materials Tracking": lambda: showPage(
        "Materials Tracking"
    ),
    "Invoice Generation": lambda: showPage(
        "Invoice Generation"
    ),
    "Invoice Generation": showInvoices,
    "Generate Reports": lambda: showPage(
        "Generate Reports"
    )
}


# Navigation buttons
for option, function in menuOptions.items():
    tk.Button(
        sidebar,
        text=option,
        font=("Arial", 11),
        bg="#293F56",
        fg="white",
        activebackground="#527DA4",
        activeforeground="white",
        relief="flat",
        anchor="w",
        padx=15,
        pady=12,
        command=function
    ).pack(fill="x", padx=5, pady=3)


# Exit button
tk.Button(
    sidebar,
    text="Exit",
    font=("Arial", 11),
    bg="#A94442",
    fg="white",
    relief="flat",
    command=root.destroy
).pack(
    side="bottom",
    fill="x",
    padx=10,
    pady=15
)


# Start application
showDashboard()
root.mainloop()
