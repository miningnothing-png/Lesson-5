actual_cost = float(input("Please enter the actual product cost: "))
sale_amount = float(input("please enter the sale amount: "))
if (sale_amount > actual_cost):
    amount = sale_amount - actual_cost
    print("Total profit = {0}".format(amount))
else:
    print("No Profit!")