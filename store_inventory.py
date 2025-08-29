store = {
	"laptop" : {"price": 1200, "quantity": 5},
	"headphones": {"price":150, "quantity":10},
	"mouse": {"price": 40, "quantity": 20}
	}
def add_product(store):
	product_name = input("Product to add\n")
	if product_name in store:
		print(f"{product_name} already in store")
		start()
	else:
		price = float(input("Price\n"))
		quantity = int(input("Quantity\n"))
		product_details = {
			"price": price,
			"quantity": quantity
			}
	store.update({product_name:product_details})
	print(f"{product_name} added successfully!")
	start()
#Update stock
def update_stock():
	product_name = input("product to update\n")
	if product_name in store:
		print("""
1. Update Price
2. Update Quantity
		""")
		choice = int(input(""))
		if choice == 1:
			new_price = float(input("Update Price\n"))
			store[product_name]["price"] = new_price
			start()
		elif choice == 2:
			new_quantity = int(input("Update Quantity\n"))
			store[product_name]["quantity"] += new_quantity
			start()
		else:
			print("Invalid input")

#A function to update products

def sell_product():
	product_name = input("Product to sell\n")
	if product_name in store:
		quantity_to_sell = int(input("Quantity\n"))
		if quantity_to_sell > store[product_name]["quantity"]:
			print(f"Only {store[product_name]['quantity']} left in store")
			start()
		else:
			store[product_name]["quantity"] -= quantity_to_sell
			amount_sold = store[product_name]["price"] * quantity_to_sell
			print(f"You have sold {quantity_to_sell} {product_name} for ${amount_sold}")
			start()
	else:
		print(f"{product_name} not in stock")
		start()


#A function to determine the most expensive product

def most_expensive_product():
	most_expensive = 0
	for product in store:
		if store[product]["price"] > most_expensive:
			most_expensive = store[product]["price"]
			expensive_item = product
	print(f"{expensive_item} is the most expensive at ${most_expensive}")
#A start function to begin the program

def start():
	execute = True
	while execute:
		print("""
1. Add product
2. Update Stock
3. Sell Products 
4. Display inventory
5. Most expensive Products
6. Total Potential Sales
7. Exit
		""")
		user_choice = int(input(""))
		if user_choice == 1:
			add_product(store)
		elif user_choice == 2:
			update_stock()
		elif user_choice == 3:
			sell_product()
		elif user_choice == 4:
			display_inventory()
			continue
		elif user_choice == 5:
			most_expensive_product()
		elif user_choice == 6:
			total_potential_sales()
		elif user_choice == 7:
			exit()
		else:
			print("Invalid input")
		return execute
# A function to add products to the store

	start()


def display_inventory():
	for products in store:
		print(products )
		print(f"Price: {store[products]['price']}, Quantity: {store[products]['quantity']}")
		print()
#def most_expensive_product()

#def total_potential_sales()
def exit():
	print("Goodbye")
	execute = False
start()
