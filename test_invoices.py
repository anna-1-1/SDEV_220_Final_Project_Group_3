
import unittest
from decimal import Decimal
import abc_painting_contractors_system as system


class TestInvoiceGeneration(unittest.TestCase):

    def setUp(self):
        # Preserve original application data
        self.originalCustomers = system.customerList[:]
        self.originalInvoices = system.invoiceList[:]

        # Reset collections before each test
        system.customerList.clear()
        system.invoiceList.clear()

        # Create a test customer
        customer = system.Customer(
            1000,
            "John",
            "Smith",
            "765-555-0100",
            "john@example.com",
            "123 Main Street"
        )

        system.customerList.append(customer)

    def tearDown(self):
        # Restore original application data
        system.customerList[:] = self.originalCustomers
        system.invoiceList[:] = self.originalInvoices

    # ==========================================
    # Sales Tax Tests
    # ==========================================

    def test_calculate_sales_tax(self):
        result = system.calculateSalesTax(500, 7)
        self.assertEqual(result, Decimal("35.00"))

    def test_calculate_sales_tax_large_amount(self):
        result = system.calculateSalesTax(1000, 7)
        self.assertEqual(result, Decimal("70.00"))

    def test_zero_tax_rate(self):
        result = system.calculateSalesTax(500, 0)
        self.assertEqual(result, Decimal("0.00"))

    def test_zero_project_cost(self):
        result = system.calculateSalesTax(0, 7)
        self.assertEqual(result, Decimal("0.00"))

    def test_sales_tax_rounding(self):
        result = system.calculateSalesTax("10.50", 7)
        self.assertEqual(result, Decimal("0.74"))

    def test_negative_project_cost(self):
        with self.assertRaises(ValueError):
            system.calculateSalesTax(-500, 7)

    def test_negative_tax_rate(self):
        with self.assertRaises(ValueError):
            system.calculateSalesTax(500, -7)

    def test_tax_rate_above_100(self):
        with self.assertRaises(ValueError):
            system.calculateSalesTax(500, 101)

    def test_non_finite_amount(self):
        with self.assertRaises(ValueError):
            system.calculateSalesTax("NaN", 7)

    def test_infinite_tax_rate(self):
        with self.assertRaises(ValueError):
            system.calculateSalesTax(500, "Infinity")

    # ==========================================
    # Customer Invoice Tests
    # ==========================================

    def test_generate_customer_invoice(self):
        invoice = system.generateCustomerInvoice(
            1000, 500, 7
        )

        self.assertIsInstance(invoice, system.Invoice)
        self.assertEqual(invoice.customerID, 1000)
        self.assertEqual(invoice.invoiceID, 2000)
        self.assertEqual(len(system.invoiceList), 1)
        self.assertIn(invoice, system.invoiceList)

    def test_invoice_subtotal(self):
        invoice = system.generateCustomerInvoice(
            1000, 500, 7
        )

        self.assertEqual(
            invoice.subtotal,
            Decimal("500.00")
        )

    def test_invoice_sales_tax(self):
        invoice = system.generateCustomerInvoice(
            1000, 500, 7
        )

        self.assertEqual(
            invoice.salesTax,
            Decimal("35.00")
        )

    def test_invoice_total(self):
        invoice = system.generateCustomerInvoice(
            1000, 500, 7
        )

        self.assertEqual(
            invoice.total,
            Decimal("535.00")
        )

    def test_invalid_customer_id(self):
        with self.assertRaises(ValueError):
            system.generateCustomerInvoice(
                9999, 500, 7
            )

        self.assertEqual(len(system.invoiceList), 0)

    def test_invalid_invoice_amount(self):
        with self.assertRaises(ValueError):
            system.generateCustomerInvoice(
                1000, -500, 7
            )

        self.assertEqual(len(system.invoiceList), 0)

    def test_unique_invoice_ids(self):
        invoice1 = system.generateCustomerInvoice(
            1000, 500, 7
        )

        invoice2 = system.generateCustomerInvoice(
            1000, 800, 7
        )

        self.assertEqual(invoice1.invoiceID, 2000)
        self.assertEqual(invoice2.invoiceID, 2001)
        self.assertNotEqual(
            invoice1.invoiceID,
            invoice2.invoiceID
        )

    # ==========================================
    # Invoice Display Tests
    # ==========================================

    def test_display_invoice(self):
        invoice = system.generateCustomerInvoice(
            1000, 500, 7
        )

        invoiceText = system.displayInvoice(invoice)

        self.assertIsInstance(invoiceText, str)
        self.assertIn("CUSTOMER INVOICE", invoiceText)
        self.assertIn("John Smith", invoiceText)
        self.assertIn("Invoice ID: 2000", invoiceText)
        self.assertIn("Subtotal: $500.00", invoiceText)
        self.assertIn("Sales Tax: $35.00", invoiceText)
        self.assertIn("Total: $535.00", invoiceText)
        self.assertIn(
            "Payment Status: Unpaid",
            invoiceText
        )

    # ==========================================
    # Payment Status Tests
    # ==========================================

    def test_default_payment_status(self):
        invoice = system.generateCustomerInvoice(
            1000, 500, 7
        )

        self.assertEqual(
            invoice.paymentStatus,
            "Unpaid"
        )

    def test_update_payment_status_paid(self):
        invoice = system.generateCustomerInvoice(
            1000, 500, 7
        )

        updatedInvoice = system.recordPaymentStatus(
            invoice.invoiceID,
            "Paid"
        )

        self.assertEqual(invoice.paymentStatus, "Paid")
        self.assertIs(updatedInvoice, invoice)

    def test_update_payment_status_partially_paid(self):
        invoice = system.generateCustomerInvoice(
            1000, 500, 7
        )

        system.recordPaymentStatus(
            invoice.invoiceID,
            "Partially Paid"
        )

        self.assertEqual(
            invoice.paymentStatus,
            "Partially Paid"
        )

    def test_update_payment_status_unpaid(self):
        invoice = system.generateCustomerInvoice(
            1000, 500, 7
        )

        system.recordPaymentStatus(
            invoice.invoiceID,
            "Paid"
        )

        system.recordPaymentStatus(
            invoice.invoiceID,
            "Unpaid"
        )

        self.assertEqual(
            invoice.paymentStatus,
            "Unpaid"
        )

    def test_invalid_payment_status(self):
        invoice = system.generateCustomerInvoice(
            1000, 500, 7
        )

        with self.assertRaises(ValueError):
            system.recordPaymentStatus(
                invoice.invoiceID,
                "Invalid"
            )

        self.assertEqual(
            invoice.paymentStatus,
            "Unpaid"
        )

    def test_invalid_invoice_id(self):
        with self.assertRaises(ValueError):
            system.recordPaymentStatus(
                9999,
                "Paid"
            )

    def test_display_updated_payment_status(self):
        invoice = system.generateCustomerInvoice(
            1000, 500, 7
        )

        system.recordPaymentStatus(
            invoice.invoiceID,
            "Paid"
        )

        invoiceText = system.displayInvoice(invoice)

        self.assertIn(
            "Payment Status: Paid",
            invoiceText
        )


if __name__ == "__main__":
    unittest.main()
