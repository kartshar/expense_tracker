import frappe

def execute(filters=None):
    columns = get_columns()
    data = get_data(filters)
    return columns, data


def get_columns():
    return [
        {"label": "Date", "fieldname": "date", "fieldtype": "Date", "width": 120},
        {"label": "Type", "fieldname": "type", "fieldtype": "Data", "width": 100},
    
        {"label": "Amount", "fieldname": "amount", "fieldtype": "Currency", "width": 120},
        {"label": "Wallet", "fieldname": "wallet", "fieldtype": "Link", "options": "Wallet", "width": 150},
    ]


def get_data(filters):
    data = []

    # Income Data
    incomes = frappe.get_all("income",
        fields=["date", "amount", "wallet"]
    )

    for inc in incomes:
        data.append({
            "date": inc.date,
            "type": "Income",
        
            "amount": inc.amount,
            "wallet": inc.wallet
        })

    # Expense Data
    expenses = frappe.get_all("Expense",
        fields=["date", "amount", "category", "wallet"]
    )

    for exp in expenses:
        data.append({
            "date": exp.date,
            "type": "Expense",
        
            "amount": exp.amount,
            "wallet": exp.wallet
        })

    return data