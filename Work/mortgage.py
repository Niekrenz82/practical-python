# mortgage.py
#
# Exercise 1.7

principal = 5e5
rate = 0.05
payment_org = 2684.11
total_paid = 0
months = 0

extra_payment_start_month = 61
extra_payment_end_month = 108
extra_payment = 1000

table = [(months, total_paid, principal)]

while principal > 0:
    if months < extra_payment_end_month and extra_payment_start_month < months:
        payment =  payment_org + extra_payment
    else:
        payment = payment_org
    principal = principal * (1+rate/12) - payment
    total_paid += payment
    print(total_paid)
    months += 1
    table.append((months, total_paid, principal))

print(f'Total paid: {total_paid}')
print(f'Total months: {months}')
print(table)