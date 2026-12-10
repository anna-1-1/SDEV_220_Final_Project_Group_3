
import unittest
from datetime import date
from decimal import Decimal
from types import SimpleNamespace

import reports


# ==========================================
# Job Report Tests
# ==========================================

class TestJobReports(unittest.TestCase):

    def setUp(self):
        self.referenceDate = date(2026, 12, 10)

        self.completedJob = SimpleNamespace(
            job_id=101,
            project_name="Living Room Painting",
            painter="John Smith",
            start_date="2026-12-01",
            completion_date="2026-12-05"
        )

        self.activeJob = SimpleNamespace(
            job_id=102,
            project_name="Bedroom Painting",
            painter="Mike Brown",
            start_date="2026-12-08",
            completion_date="2026-12-12"
        )

        self.upcomingJob = SimpleNamespace(
            job_id=103,
            project_name="Kitchen Painting",
            painter="John Smith",
            start_date="2026-12-15",
            completion_date="2026-12-18"
        )

        self.jobs = [
            self.completedJob,
            self.activeJob,
            self.upcomingJob
        ]

    def test_completed_job_status(self):
        self.assertEqual(
            reports.getJobStatus(
                self.completedJob,
                self.referenceDate
            ),
            "Completed"
        )

    def test_upcoming_job_status(self):
        self.assertEqual(
            reports.getJobStatus(
                self.upcomingJob,
                self.referenceDate
            ),
            "Upcoming"
        )

    def test_in_progress_job_status(self):
        self.assertEqual(
            reports.getJobStatus(
                self.activeJob,
                self.referenceDate
            ),
            "In Progress"
        )

    def test_completed_jobs_report(self):
        self.assertEqual(
            reports.getCompletedJobs(
                self.jobs,
                self.referenceDate
            ),
            [self.completedJob]
        )

    def test_upcoming_jobs_report(self):
        self.assertEqual(
            reports.getUpcomingJobs(
                self.jobs,
                self.referenceDate
            ),
            [self.upcomingJob]
        )

    def test_in_progress_jobs_report(self):
        self.assertEqual(
            reports.getInProgressJobs(
                self.jobs,
                self.referenceDate
            ),
            [self.activeJob]
        )

    def test_empty_job_reports(self):
        for reportFunction in (
            reports.getCompletedJobs,
            reports.getUpcomingJobs,
            reports.getInProgressJobs
        ):
            self.assertEqual(
                reportFunction([], self.referenceDate),
                []
            )

    def test_invalid_date_range(self):
        job = SimpleNamespace(
            start_date="2026-12-20",
            completion_date="2026-12-15"
        )

        with self.assertRaises(ValueError):
            reports.getJobStatus(
                job,
                self.referenceDate
            )

    def test_invalid_date_format(self):
        job = SimpleNamespace(
            start_date="invalid",
            completion_date="2026-12-15"
        )

        with self.assertRaises(ValueError):
            reports.getJobStatus(
                job,
                self.referenceDate
            )

    def test_job_starting_today(self):
        job = SimpleNamespace(
            start_date="2026-12-10",
            completion_date="2026-12-15"
        )

        self.assertEqual(
            reports.getJobStatus(
                job,
                self.referenceDate
            ),
            "In Progress"
        )

    def test_job_ending_today(self):
        job = SimpleNamespace(
            start_date="2026-12-05",
            completion_date="2026-12-10"
        )

        self.assertEqual(
            reports.getJobStatus(
                job,
                self.referenceDate
            ),
            "In Progress"
        )

    def test_completed_jobs_sorting(self):
        recentJob = SimpleNamespace(
            job_id=104,
            start_date="2026-12-06",
            completion_date="2026-12-09"
        )

        result = reports.getCompletedJobs(
            [self.completedJob, recentJob],
            self.referenceDate
        )

        self.assertEqual(
            result,
            [recentJob, self.completedJob]
        )

    def test_upcoming_jobs_sorting(self):
        laterJob = SimpleNamespace(
            job_id=105,
            start_date="2026-12-20",
            completion_date="2026-12-25"
        )

        result = reports.getUpcomingJobs(
            [laterJob, self.upcomingJob],
            self.referenceDate
        )

        self.assertEqual(
            result,
            [self.upcomingJob, laterJob]
        )


# ==========================================
# Monthly Revenue Tests
# ==========================================

class TestMonthlyRevenue(unittest.TestCase):

    def setUp(self):
        self.invoices = [
            self.createInvoice(
                "2026-12-01", "500", "35",
                "535", "Paid"
            ),
            self.createInvoice(
                "2026-12-05", "800", "56",
                "856", "Unpaid"
            ),
            self.createInvoice(
                "2026-12-10", "1000", "70",
                "1070", "Partially Paid"
            ),
            self.createInvoice(
                "2026-11-15", "200", "14",
                "214", "Paid"
            )
        ]

    def createInvoice(
        self, invoiceDate, subtotal,
        salesTax, total, paymentStatus
    ):
        return SimpleNamespace(
            invoiceDate=invoiceDate,
            subtotal=Decimal(subtotal),
            salesTax=Decimal(salesTax),
            total=Decimal(total),
            paymentStatus=paymentStatus
        )

    def test_monthly_invoice_count(self):
        report = reports.getMonthlyRevenue(
            self.invoices, 2026, 12
        )

        self.assertEqual(report["totalInvoices"], 3)

    def test_monthly_billed_revenue(self):
        report = reports.getMonthlyRevenue(
            self.invoices, 2026, 12
        )

        self.assertEqual(
            report["billedRevenue"],
            Decimal("2300.00")
        )

    def test_monthly_sales_tax(self):
        report = reports.getMonthlyRevenue(
            self.invoices, 2026, 12
        )

        self.assertEqual(
            report["salesTax"],
            Decimal("161.00")
        )

    def test_monthly_total_invoiced(self):
        report = reports.getMonthlyRevenue(
            self.invoices, 2026, 12
        )

        self.assertEqual(
            report["totalInvoiced"],
            Decimal("2461.00")
        )

    def test_paid_invoices(self):
        report = reports.getMonthlyRevenue(
            self.invoices, 2026, 12
        )

        self.assertEqual(report["paidInvoices"], 1)

        self.assertEqual(
            report["paidAmount"],
            Decimal("535.00")
        )

    def test_unpaid_invoices(self):
        report = reports.getMonthlyRevenue(
            self.invoices, 2026, 12
        )

        self.assertEqual(report["unpaidInvoices"], 1)

        self.assertEqual(
            report["unpaidAmount"],
            Decimal("856.00")
        )

    def test_partially_paid_invoices(self):
        report = reports.getMonthlyRevenue(
            self.invoices, 2026, 12
        )

        self.assertEqual(
            report["partiallyPaidInvoices"], 1
        )

        self.assertEqual(
            report["partiallyPaidAmount"],
            Decimal("1070.00")
        )

    def test_month_filter(self):
        report = reports.getMonthlyRevenue(
            self.invoices, 2026, 11
        )

        self.assertEqual(report["totalInvoices"], 1)

        self.assertEqual(
            report["billedRevenue"],
            Decimal("200.00")
        )

    def test_year_filter(self):
        report = reports.getMonthlyRevenue(
            self.invoices, 2025, 12
        )

        self.assertEqual(report["totalInvoices"], 0)

    def test_empty_invoice_list(self):
        report = reports.getMonthlyRevenue(
            [], 2026, 12
        )

        self.assertEqual(report["totalInvoices"], 0)

        self.assertEqual(
            report["totalInvoiced"],
            Decimal("0.00")
        )

    def test_invalid_month(self):
        for month in (0, 13, -1):
            with self.subTest(month=month):
                with self.assertRaises(ValueError):
                    reports.getMonthlyRevenue(
                        self.invoices, 2026, month
                    )

    def test_invalid_year(self):
        for year in (0, -2026, 10000):
            with self.subTest(year=year):
                with self.assertRaises(ValueError):
                    reports.getMonthlyRevenue(
                        self.invoices, year, 12
                    )

    def test_invalid_payment_status(self):
        invoice = self.createInvoice(
            "2026-12-01", "500", "35",
            "535", "Invalid"
        )

        with self.assertRaises(ValueError):
            reports.getMonthlyRevenue(
                [invoice], 2026, 12
            )


# ==========================================
# Project Profitability Tests
# ==========================================

class TestProjectProfitability(unittest.TestCase):

    def test_profitable_project(self):
        report = reports.calculateProjectProfitability(
            1500, 440, 271
        )

        self.assertEqual(
            report["profit"],
            Decimal("789.00")
        )

        self.assertEqual(
            report["profitMargin"],
            Decimal("52.60")
        )

        self.assertEqual(
            report["status"], "Profitable"
        )

    def test_unprofitable_project(self):
        report = reports.calculateProjectProfitability(
            500, 440, 271
        )

        self.assertEqual(
            report["profit"],
            Decimal("-211.00")
        )

        self.assertEqual(
            report["profitMargin"],
            Decimal("-42.20")
        )

        self.assertEqual(report["status"], "Loss")

    def test_break_even_project(self):
        report = reports.calculateProjectProfitability(
            711, 440, 271
        )

        self.assertEqual(
            report["profit"],
            Decimal("0.00")
        )

        self.assertEqual(
            report["profitMargin"],
            Decimal("0.00")
        )

        self.assertEqual(
            report["status"], "Break Even"
        )

    def test_zero_revenue(self):
        report = reports.calculateProjectProfitability(
            0, 440, 271
        )

        self.assertIsNone(report["profitMargin"])

        self.assertEqual(
            report["profit"],
            Decimal("-711.00")
        )

    def test_zero_cost(self):
        report = reports.calculateProjectProfitability(
            1000, 0, 0
        )

        self.assertEqual(
            report["profit"],
            Decimal("1000.00")
        )

        self.assertEqual(
            report["profitMargin"],
            Decimal("100.00")
        )

    def test_total_project_cost(self):
        report = reports.calculateProjectProfitability(
            1500, 440, 271
        )

        self.assertEqual(
            report["totalCost"],
            Decimal("711.00")
        )

    def test_negative_revenue(self):
        with self.assertRaises(ValueError):
            reports.calculateProjectProfitability(
                -100, 440, 271
            )

    def test_negative_labor_cost(self):
        with self.assertRaises(ValueError):
            reports.calculateProjectProfitability(
                1500, -440, 271
            )

    def test_negative_material_cost(self):
        with self.assertRaises(ValueError):
            reports.calculateProjectProfitability(
                1500, 440, -271
            )

    def test_invalid_financial_amount(self):
        with self.assertRaises(ValueError):
            reports.calculateProjectProfitability(
                "invalid", 440, 271
            )

    def test_non_finite_amount(self):
        for amount in ("NaN", "Infinity"):
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                    reports.calculateProjectProfitability(
                        amount, 440, 271
                    )

    def test_financial_rounding(self):
        report = reports.calculateProjectProfitability(
            "100.005", "20.005", "10.005"
        )

        self.assertEqual(
            report["revenue"],
            Decimal("100.01")
        )

        self.assertEqual(
            report["totalCost"],
            Decimal("30.02")
        )

        self.assertEqual(
            report["profit"],
            Decimal("69.99")
        )

    def test_invoice_and_estimate_profitability(self):
        invoice = SimpleNamespace(
            invoiceID=2000,
            customerID=1000,
            subtotal=Decimal("1500.00"),
            paymentStatus="Paid"
        )

        estimate = SimpleNamespace(
            estimateID=1000,
            customerID=1000,
            laborCost=Decimal("440.00"),
            materialCost=Decimal("271.00")
        )

        report = reports.getProjectProfitability(
            invoice, estimate
        )

        self.assertEqual(
            report["profit"],
            Decimal("789.00")
        )

        self.assertEqual(report["invoiceID"], 2000)
        self.assertEqual(report["estimateID"], 1000)
        self.assertEqual(report["customerID"], 1000)
        self.assertEqual(report["paymentStatus"], "Paid")

    def test_mismatched_customers(self):
        invoice = SimpleNamespace(
            customerID=1000
        )

        estimate = SimpleNamespace(
            customerID=1001
        )

        with self.assertRaises(ValueError):
            reports.getProjectProfitability(
                invoice, estimate
            )


if __name__ == "__main__":
    unittest.main()
