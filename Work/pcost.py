# pcost.py
#
# Exercise 1.27
import csv
import sys
import report

def portfolio_cost(file_name: str, verbose = False) -> float:
    'Calculates the total market value of a portfolio'
    
    total_price = 0

    # f = open(file_name, 'rt')
    # rows = csv.reader(f)
    # headers = next(rows)
    # for i, row in enumerate(rows):
    #     # row = line.split(',')
    #     record = dict(zip(headers, row))
    #     try:
    #         total_price += int(record['shares']) * float(record['price'][:5])
    #     except ValueError:
    #         print(f'Could not read line nr {i}')
    #         # continue
    #     if verbose:
    #         print(row[1])
    
    portfolio = report.read_portfolio(file_name=file_name)
    
    for row in portfolio:
        total_price += row['shares'] * row['price']
    
    return total_price

# if len(sys.argv) == 2:
#     filename = sys.argv[1]
# else:
#     filename = 'Work/Data/portfolio.csv'
    
# cost = portfolio_cost(filename)
# print(f'Total price: {cost}')

def main(argv):
    cost = portfolio_cost(file_name=argv[1])
    print(f'Total price: {cost}')
    
if __name__ == '__main__':
    import sys
    main(sys.argv)