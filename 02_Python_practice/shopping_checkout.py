def checkout(customer_name,*item_prices,**adjustments):
	total = 0
	for i in item_prices:
		total+=i
	if "coupon" in adjustments:
		total= total-adjustments["coupon"]
	if "shipping" in adjustments:
		total = adjustments["shipping"]+total
	return customer_name,total
name,bill = checkout("Samyu",10, 100, 298, 1008, 736, coupon=500, shipping=0)
print(name,bill)