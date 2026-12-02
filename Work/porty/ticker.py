from .follow import follow
import csv
from . import tableformat
from . import report

def select_columns(rows, idx):
    for row in rows:
        yield [row[i] for i in idx]
        
def convert_types(rows, types):
    for row in rows:
        yield [func(val) for func, val in zip(types, row)]
        
def make_dicts(rows, headers):
    for row in rows:
        yield dict(zip(headers, row))
        
def filter_symbols(rows, names):
    # for row in rows:
    #     if row['name'] in names:
    #         yield row
    return (row for row in rows if row['name'] in names)

def parse_stock_data(lines):
    rows = csv.reader(lines)
    rows = select_columns(rows, [0, 1, 4])
    rows = convert_types(rows, [str, float, float])
    rows = make_dicts(rows, ['name', 'price', 'change'])
    return rows 

def ticker(portfolio, logfile, ftm):
    lines = follow(logfile)
    rows = parse_stock_data(lines)
    portfolio = report.read_portfolio(portfolio)
    rows = filter_symbols(rows, portfolio)
    formatter = tableformat.create_formatter(ftm)
    formatter.headings(['Name', 'Price', 'Change'])
    for row in rows:
        formatter.row([row['name'], str(row['price']), str(row['change'])])

if __name__ == '__main__':
    lines = follow('Data/stocklog.csv')
    rows = parse_stock_data(lines)
    for row in rows:
        print(row)