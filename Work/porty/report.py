# report.py
#
# Exercise 2.4
import csv
from pprint import pprint
from . import fileparse
from . import stock
from . import tableformat
from .portfolio import Portfolio

def read_portfolio(file_name: str, **opt) -> list:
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
    
    with open(file_name, 'rt') as f:
       portfolio = Portfolio.from_csv(f)
    
    return portfolio

def read_prices(filename):
    #  data = {}
    #  with open(filename, 'rt') as f:
    #      rows = csv.reader(f)
    #      for row in rows:
    #         #  print(row)
    #          data[row[0]]=row[1]
    #  return data
    
    with open(filename, 'rt') as f:
        return dict(fileparse.parse_csv(f,
                                         types=[str, float],
                                         has_header=False,
                                         delimiter=','))
 
 # calcualte the current gains


def make_report(portfolio, prices):
    report = []
    for holding in portfolio:
        report.append((
            holding.name,
            holding.shares,
            holding.price,
            float(prices[holding.name]) - holding.price
        ))
        
    return report


def print_report(report, formatter):
    headers = ('Name', 'Shares', 'Price', 'Change')

    # for c in headers:
    #     print(f'{c:>10s} ', end='')
    # print('')
    # print(('-'*10+' ')*4)
    formatter.headings(headers)
    for name, shares, price, change in report:
        rowdata = [name, str(shares), f'{price:>10.2f}', f'{change:>10.2f}']
        formatter.row(rowdata)
        
def portfolio_report(file_portfolio: str, file_price: str, fmt='txt'):
    portfolio = read_portfolio(file_portfolio)
    prices = read_prices(file_price)
    report = make_report(portfolio, prices)
    formatter = tableformat.create_formatter(fmt=fmt)
    print_report(report, formatter=formatter) 
        
# print_report(make_report_args())

def main(argv):
    portfolio_report(file_portfolio=argv[1], file_price=argv[2], fmt=argv[3])
    
if __name__ == '__main__':
    
    import logging
    logging.basicConfig(
        filename = 'app.log',            # Name of the log file (omit to use stderr)
        filemode = 'w',                  # File mode (use 'a' to append)
        level    = logging.DEBUG,      # Logging level (DEBUG, INFO, WARNING, ERROR, or CRITICAL)
    )
    
    import sys
    main(sys.argv)

