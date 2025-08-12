#create a function to calculate the final  price after a discount    
#prompt the user to enter the original price and discount percentage

def calculate_discount(price, discount_percent):
	"""
	Calculates the final price after applying a discount if discount_percent >= 20.
	Returns the final price (discounted or original).
	"""
	if discount_percent >= 20:
		discount_amount = (discount_percent / 100) * price
		return price - discount_amount
	else:
		return price

# Get user input and call the function
try:
	price = float(input("Enter the original price: "))
	discount_percent = float(input("Enter the discount percentage: "))
	final_price = calculate_discount(price, discount_percent)
	if discount_percent >= 20:
		print(f"The final price after a {discount_percent}% discount is: {final_price:.2f}")
	else:
		print(f"No discount applied. The original price is: {final_price:.2f}")
except ValueError:
	print("Please enter valid numeric values for price and discount percentage.")
