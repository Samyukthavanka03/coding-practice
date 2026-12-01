
def invoice(client_name,hourly_rate,*task_hours,tax = 18,**modifiers):
  total_bill = 0
  for i in task_hours:
    total_bill+=i*hourly_rate
  if "rush_percentage" in modifiers:
    total_bill = ((modifiers["rush_percentage"]/100)*total_bill)+total_bill
  if "discount" in modifiers:
    total_bill = total_bill - modifiers["discount"]
  total_bill = ((tax/100)*total_bill)+total_bill
  return client_name, round(total_bill,2)
name,bill = invoice("Samyu",500,30, discount=1000, rush_percentage = 20)
print(f"Mr/Ms {name} Your total bill is:",bill)
