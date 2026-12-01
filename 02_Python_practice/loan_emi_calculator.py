def caluclate_loan(principal, annual_rate = 11.75, years =3):
	r = (annual_rate/12)/100
	n = years*12
	emi = (principal*r*((1+r)**n))/(((1+r)**n)-1)
	total_interest = (emi*n)-principal
	return round(emi,2), round(total_interest,2)
monthly_emi, interest = caluclate_loan(4200000)
print("Monthly EMI is:", monthly_emi)
print("Total interest paid is:", interest)