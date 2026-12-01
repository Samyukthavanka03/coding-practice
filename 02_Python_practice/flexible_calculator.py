def calculate_average(*marks):
  total = 0
  for i in marks:
    total+=i
  average = total/len(marks)
  return average
print(calculate_average(10,20,30))
print(calculate_average(10,20,30,40,50))

discount_price = lambda price,discount:price-(price*(discount/100))
print(discount_price(100,10))