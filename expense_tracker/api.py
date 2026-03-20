import frappe

# ✅ Add Income
@frappe.whitelist()
def add_income(date, amount, source, wallet, email):
    income = frappe.get_doc({
        "doctype": "income",
        "date": date,
        "amount": float(amount),
        "source": source,
        "wallet": wallet,
        "email" : email
    })

    income.insert(ignore_permissions=True)
    frappe.db.commit()

    return {"status": "success"}



#add expenese
@frappe.whitelist()
def add_expense(date, amount, category, wallet):
    expense = frappe.get_doc({
        "doctype": "Expense",
        "date": date,
        "amount": float(amount),
        "category": category,
        "wallet": wallet
    })

    expense.insert(ignore_permissions=True)
    frappe.db.commit()

    return {"status": "success"}
# # ✅ Get Income
# @frappe.whitelist()
# def get_income():
#     return frappe.get_all(
#         "income",
#         fields=["date", "amount", "source", "wallet"],
#         order_by="date desc"
#     )

#dashboard data
# @frappe.whitelist()
# def get_dashboard_data():

#     income = frappe.get_all("Income", fields=["amount"])
#     total_income = sum([i.amount for i in income]) if income else 0

#     expense = frappe.get_all("Expense", fields=["amount"])
#     total_expense = sum([e.amount for e in expense]) if expense else 0

#     balance = total_income - total_expense

#     return {
#         "total_income": total_income,
#         "total_expense": total_expense,
#         "balance": balance
#     }
# # ✅ Get Wallets
@frappe.whitelist()
def get_wallets():
    return frappe.get_all("Wallet", fields=["name"])


@frappe.whitelist()
def get_category():
    return frappe.get_all("Expense Type", fields=["name"])


@frappe.whitelist()
def send_test_email():
    frappe.sendmail(
        recipients=["kartik800576@gmail.com"],
        subject="Test Notification ⏰",
        message="hii i hope you are doing well this is the reminder that if you dont enter the income or expense for the day please enter if you entered then ignore this mail from team expense tracker 🚀"
    )


