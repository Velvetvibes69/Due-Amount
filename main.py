def due_amount(total_bill, amount_paid):
    due = total_bill - amount_paid
    print("Customer's due amount =", due)

bill = float(input("Enter total bill amount: "))
paid = float(input("Enter amount paid: "))

due_amount(total_bill=bill, amount_paid=paid)