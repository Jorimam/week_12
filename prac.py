store = {
	"laptop" : {"price": 1200, "quantity": 5},
	"headphones": {"price":150, "quantity":10},
	"mouse": {"price": 40, "quantity": 20}
	}
most = 0
for items in store:
	#print(items)
	#print(store[items]["price"])
	store[items]["quantity"] += 10
	most = items
	#print(store[items]["quantity"])
	if store[items]["quantity"] > 19:
		print(items)
#print(most)

