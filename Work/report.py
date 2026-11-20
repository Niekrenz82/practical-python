# report.py
#
# Exercise 2.4
import csv
from pprint import pprint

def read_portfolio(file_name: str) -> list:
    'Function that takes in a csv file, and converts to a list'
    table = []
    
    with open(file_name, 'rt') as f:
        rows = csv.reader(f)
        header = next(rows)
        for row in rows:
            table.append(
                {
                    'name': row[0],
                    'shares': int(row[1]),
                    'price': float(row[2])
                }
            )
    
    return table

def read_prices(filename):
     data = {}
     with open(filename, 'rt') as f:
         rows = csv.reader(f)
         for row in rows:
            #  print(row)
             data[row[0]]=row[1]
     return data
 
 # calcualte the current gains
 
portfolio = read_portfolio('Work/data/portfolio.csv')
prices = read_prices('Work/Data/prices.csv')

def make_report(portfolio, prices):
    report = []
    for holding in portfolio:
        report.append((
            holding['name'],
            holding['shares'],
            holding['price'],
            float(prices[holding['name']]) - holding['price']
        ))
        
    return report

def make_report_args():
    return make_report(portfolio, prices)


report = make_report_args()
headers = ('Name', 'Shares', 'Price', 'Change')

for c in headers:
    print(f'{c:>10s} ', end='')
print('')
print(('-'*10+' ')*4)
for name, shares, price, change in report:
    print(f'{name:>10s} {shares:>10d} {price:>10.2f} {change:>10.2f}')

# pprint(make_report(portfolio, prices))

# print(prices)

# gain = 0
# for holding in portfolio:
#     stock = holding['name']
#     PL = (float(prices[stock]) - holding['price'])*holding['shares']
#     print(f'P&L for {stock}: {PL}')
#     gain += PL
# print(f'Total Gain: {gain}')
