
customer_name = input("Enter customer's full name: ")

account_balance = float(input("Enter account balance: "))

membership_status = input("Does the customer have a membership card? (True/False): ")
is_member = membership_status == "True"

product_names = []
unit_prices = []
quantities = []
subtotals = []

total_cost = 0
total_quantity = 0
total_discount = 0
total_amount_payable = 0

payment_status = "Payment successful"

another_purchase = "yes"

while another_purchase == "yes":

    number_of_products = int(input("How many different products do you want to purchase? "))

    purchase_cost = 0
    purchase_quantity = 0

    for product in range(number_of_products):
        product_name = input("Enter product name: ")
        unit_price = float(input("Enter unit price: "))
        quantity = int(input("Enter quantity: "))

        subtotal = unit_price * quantity

        product_names.append(product_name)
        unit_prices.append(unit_price)
        quantities.append(quantity)
        subtotals.append(subtotal)

        purchase_cost = purchase_cost + subtotal
        purchase_quantity = purchase_quantity + quantity

        total_cost = total_cost + subtotal
        total_quantity = total_quantity + quantity

        print(f"{product_name}: {quantity} × ₦{unit_price} = ₦{subtotal}")

    if purchase_quantity >= 5:
        discount = purchase_cost * 0.10
    else:
        discount = 0

    purchase_final_amount = purchase_cost - discount

    total_discount = total_discount + discount
    total_amount_payable = total_amount_payable + purchase_final_amount

    if account_balance > purchase_final_amount:
        account_balance = account_balance - purchase_final_amount
    elif account_balance == purchase_final_amount:
        account_balance = 0
    else:
        payment_status = "Insufficient Balance"

    another_purchase = input("Do you want to make another purchase? (yes/no): ")

remainder = total_quantity % 2

groups_of_two = total_quantity // 2

square_of_product_price = unit_prices[-1] ** 2

if total_cost >= 100000:
    purchase_category = "Premium Purchase"
else:
    purchase_category = "Regular Purchase"

if (total_amount_payable >= 50000 and total_quantity >= 3) or not (is_member == False):
    free_delivery = "Yes"
else:
    free_delivery = "No"

if remainder == 0:
    quantity_classification = "Even"
else:
    quantity_classification = "Odd"

print("\n========== SUPERMARKET RECEIPT ==========")

print("Store Name: Quad E")
print(f"Customer Name: {customer_name}")

print("\nProducts Purchased:")

for product in range(len(product_names)):
    print(f"Product: {product_names[product]}")
    print(f"Quantity: {quantities[product]}")
    print(f"Unit Price: ₦{unit_prices[product]}")
    print(f"Subtotal: ₦{subtotals[product]}")
    print("--------------------------------")

print(f"Total Number of Items: {total_quantity}")
print(f"Total Purchase Amount: ₦{total_cost}")
print(f"Discount: ₦{total_discount}")
print(f"Final Amount Payable: ₦{total_amount_payable}")
print(f"Payment Status: {payment_status}")
print(f"Remaining Account Balance: ₦{account_balance}")
print(f"Purchase Category: {purchase_category}")
print(f"Free Delivery: {free_delivery}")
print(f"Quantity Classification: {quantity_classification}")
print(f"Complete Groups of Two: {groups_of_two}")
print(f"Square of Last Product Price: {square_of_product_price}")

print("=========================================")
