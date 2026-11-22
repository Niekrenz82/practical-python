bill_thick = 0.001
tower_h = 250
bill_nr = 1
days = 0

# This is a comment
while bill_nr * bill_thick < tower_h:
    bill_nr = bill_nr * 2
    days += 1
    
print(f"Amount of bills: {bill_nr}")
print(f"Days: {days}")







