# report.py
#
# Exercise 2.4
import csv
from pprint import pprint
import fileparse

def read_portfolio(file_name: str) -> list:
    'Function that takes in a csv file, and converts to a list'
    # table = []
    
    # with open(file_name, 'rt') as f:
    #     rows = csv.reader(f)
    #     header = next(rows)
    #     for row in rows:
    #         table.append(
    #             {
    #                 'name': row[0],
    #                 'shares': int(row[1]),
    #                 'price': float(row[2])
    #             }
    #         )
    
    # return table
    
    return fileparse.parser_csv(filename=file_name,
                                select=['name', 'shares', 'price'],
                                types=[str, int, float],
                                delimiter=',')

def read_prices(filename):
    #  data = {}
    #  with open(filename, 'rt') as f:
    #      rows = csv.reader(f)
    #      for row in rows:
    #         #  print(row)
    #          data[row[0]]=row[1]
    #  return data
    
    return dict(fileparse.parser_csv(filename=filename,
                                     types=[str, float],
                                     has_header=False,
                                     delimiter=','))
 
 # calcualte the current gains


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

portfolio = read_portfolio('Data/portfolio.csv')
prices = read_prices('Data/prices.csv')
def make_report_args():
    return make_report(portfolio, prices)

def print_report(report):
    headers = ('Name', 'Shares', 'Price', 'Change')

    for c in headers:
        print(f'{c:>10s} ', end='')
    print('')
    print(('-'*10+' ')*4)
    for name, shares, price, change in report:
        print(f'{name:>10s} {shares:>10d} {price:>10.2f} {change:>10.2f}')
        
def portfolio_report(file_portfolio: str, file_price: str):
    portfolio = read_portfolio(file_portfolio)
    prices = read_prices(file_price)
    report = make_report(portfolio, prices)
    print_report(report) 
        
# print_report(make_report_args())

def main(argv):
    portfolio_report(file_portfolio=argv[1], file_price=argv[2])
    
if __name__ == '__main__':
    import sys
    main(sys.argv)

