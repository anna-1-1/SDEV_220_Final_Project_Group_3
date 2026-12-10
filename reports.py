
from datetime import date
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


# Determine the scheduled status of a painting job
def getJobStatus(job, referenceDate=None):
    if referenceDate is None:
        referenceDate = date.today()

    startDate = date.fromisoformat(job.start_date)
    completionDate = date.fromisoformat(job.completion_date)

    if completionDate < startDate:
        raise ValueError(
            "Completion date cannot be before the start date."
        )

    if completionDate < referenceDate:
        return "Completed"

    if startDate > referenceDate:
        return "Upcoming"

    return "In Progress"


# Return jobs with a scheduled completion date in the past
def getCompletedJobs(jobList, referenceDate=None):
    if referenceDate is None:
        referenceDate = date.today()

    completedJobs = [
        job for job in jobList
        if getJobStatus(job, referenceDate) == "Completed"
    ]

    return sorted(
        completedJobs,
        key=lambda job: (
            date.fromisoformat(job.completion_date),
            job.job_id
        ),
        reverse=True
    )


# Return jobs scheduled to start in the future
def getUpcomingJobs(jobList, referenceDate=None):
    if referenceDate is None:
        referenceDate = date.today()

    upcomingJobs = [
        job for job in jobList
        if getJobStatus(job, referenceDate) == "Upcoming"
    ]

    return sorted(
        upcomingJobs,
        key=lambda job: (
            date.fromisoformat(job.start_date),
            job.job_id
        )
    )


# Return jobs currently in progress according to their dates
def getInProgressJobs(jobList, referenceDate=None):
    if referenceDate is None:
        referenceDate = date.today()

    activeJobs = [
        job for job in jobList
        if getJobStatus(job, referenceDate) == "In Progress"
    ]

    return sorted(
        activeJobs,
        key=lambda job: (
            date.fromisoformat(job.start_date),
            job.job_id
        )
    )


# Generate monthly revenue statistics based on invoice dates
def getMonthlyRevenue(invoiceList, year, month):
    if not isinstance(year, int) or not 1 <= year <= 9999:
        raise ValueError("Invalid year.")

    if not isinstance(month, int) or not 1 <= month <= 12:
        raise ValueError("Invalid month.")

    report = {
        "year": year,
        "month": month,
        "totalInvoices": 0,
        "billedRevenue": Decimal("0.00"),
        "salesTax": Decimal("0.00"),
        "totalInvoiced": Decimal("0.00"),
        "paidAmount": Decimal("0.00"),
        "unpaidAmount": Decimal("0.00"),
        "partiallyPaidAmount": Decimal("0.00"),
        "paidInvoices": 0,
        "unpaidInvoices": 0,
        "partiallyPaidInvoices": 0
    }

    for invoice in invoiceList:
        invoiceDate = date.fromisoformat(
            invoice.invoiceDate
        )

        # Include only invoices from the selected month
        if invoiceDate.year != year:
            continue

        if invoiceDate.month != month:
            continue

        subtotal = Decimal(str(invoice.subtotal))
        salesTax = Decimal(str(invoice.salesTax))
        total = Decimal(str(invoice.total))

        report["totalInvoices"] += 1
        report["billedRevenue"] += subtotal
        report["salesTax"] += salesTax
        report["totalInvoiced"] += total

        # Group invoices by payment status
        if invoice.paymentStatus == "Paid":
            report["paidInvoices"] += 1
            report["paidAmount"] += total

        elif invoice.paymentStatus == "Unpaid":
            report["unpaidInvoices"] += 1
            report["unpaidAmount"] += total

        elif invoice.paymentStatus == "Partially Paid":
            report["partiallyPaidInvoices"] += 1
            report["partiallyPaidAmount"] += total

        else:
            raise ValueError("Invalid invoice payment status.")

    # Round financial values to two decimal places
    for key, value in report.items():
        if isinstance(value, Decimal):
            report[key] = value.quantize(
                Decimal("0.01"),
                rounding=ROUND_HALF_UP
            )

    return report


# Calculate project profitability
def calculateProjectProfitability(
    revenue,
    laborCost,
    materialCost
):
    try:
        revenue = Decimal(str(revenue))
        laborCost = Decimal(str(laborCost))
        materialCost = Decimal(str(materialCost))

    except (InvalidOperation, ValueError, TypeError):
        raise ValueError("Invalid financial amount.")

    amounts = (revenue, laborCost, materialCost)

    if not all(amount.is_finite() for amount in amounts):
        raise ValueError("Amounts must be finite.")

    if any(amount < 0 for amount in amounts):
        raise ValueError("Amounts cannot be negative.")

    # Round financial amounts
    revenue = revenue.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )

    laborCost = laborCost.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )

    materialCost = materialCost.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )

    # Calculate project costs and profit
    totalCost = laborCost + materialCost
    profit = revenue - totalCost

    # Calculate profit margin
    if revenue > 0:
        profitMargin = (
            profit / revenue * Decimal("100")
        ).quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP
        )
    else:
        profitMargin = None

    # Determine profitability status
    if profit > 0:
        status = "Profitable"

    elif profit < 0:
        status = "Loss"

    else:
        status = "Break Even"

    return {
        "revenue": revenue,
        "laborCost": laborCost,
        "materialCost": materialCost,
        "totalCost": totalCost,
        "profit": profit,
        "profitMargin": profitMargin,
        "status": status
    }


# Calculate estimated profitability using an invoice and estimate
def getProjectProfitability(invoice, estimate):
    if invoice.customerID != estimate.customerID:
        raise ValueError(
            "Invoice and estimate must belong to the same customer."
        )

    report = calculateProjectProfitability(
        invoice.subtotal,
        estimate.laborCost,
        estimate.materialCost
    )

    report["invoiceID"] = invoice.invoiceID
    report["estimateID"] = estimate.estimateID
    report["customerID"] = invoice.customerID
    report["paymentStatus"] = invoice.paymentStatus

    return report
